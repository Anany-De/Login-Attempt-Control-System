import hashlib
import hmac
import os
import time
from getpass import getpass


class LoginSystem:
    def __init__(self, username, password, max_attempts=3,
                 lock_seconds=30, clock=time.monotonic):
        self.username = username
        self.salt = os.urandom(16)
        self.password_hash = self._hash(password)
        self.max_attempts = max_attempts
        self.lock_seconds = lock_seconds
        self.clock = clock
        self.failures = 0
        self.locked_until = None

    def _hash(self, password):
        return hashlib.pbkdf2_hmac('sha256', password.encode(),
                                   self.salt, 600_000)

    def authenticate(self, username, password):
        now = self.clock()
        if self.locked_until is not None:
            if now < self.locked_until:
                return 'locked', self.locked_until - now
            self.locked_until = None
            self.failures = 0
        valid = hmac.compare_digest(self._hash(password), self.password_hash)
        if username == self.username and valid:
            self.failures = 0
            return 'success', 0
        self.failures += 1
        if self.failures >= self.max_attempts:
            self.locked_until = self.clock() + self.lock_seconds
            return 'locked', self.lock_seconds
        return 'incorrect', self.max_attempts - self.failures


def main():
    print('=== Login Attempt Control System ===')
    username = input('Create username: ')
    password = getpass('Create password: ')
    system = LoginSystem(username, password)
    del password
    while True:
        name = input('\nUsername (or /quit): ')
        if name == '/quit':
            break
        status, remaining = system.authenticate(name, getpass('Password: '))
        if status == 'success':
            print('Login successful. Access granted!')
            break
        if status == 'locked':
            print(f'Access denied. Account locked for {remaining:.0f} seconds (approx).')
        else:
            print(f'Incorrect credentials. Attempts remaining: {remaining}')


if __name__ == '__main__':
    main()
