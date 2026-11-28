import unittest
from login import LoginSystem


class LoginTests(unittest.TestCase):
    def setUp(self):
        self.now = 100
        self.system = LoginSystem('admin', 'DemoPassword!23', clock=lambda: self.now)

    def fail(self):
        return self.system.authenticate('admin', 'wrong')

    def test_correct_password(self):
        self.assertEqual(self.system.authenticate('admin', 'DemoPassword!23'), ('success', 0))

    def test_remaining_attempts(self):
        self.assertEqual(self.fail(), ('incorrect', 2))
        self.assertEqual(self.fail(), ('incorrect', 1))

    def test_lockout(self):
        for _ in range(3): result = self.fail()
        self.assertEqual(result, ('locked', 30))
        self.assertEqual(self.system.authenticate('admin', 'DemoPassword!23'), ('locked', 30))

    def test_expiry(self):
        for _ in range(3): self.fail()
        self.now += 30
        self.assertEqual(self.system.authenticate('admin', 'DemoPassword!23'), ('success', 0))

    def test_reset_after_success(self):
        self.fail()
        self.system.authenticate('admin', 'DemoPassword!23')
        self.assertEqual(self.fail(), ('incorrect', 2))

    def test_wrong_username(self):
        self.assertEqual(self.system.authenticate('other', 'DemoPassword!23'), ('incorrect', 2))

if __name__ == '__main__': unittest.main()
