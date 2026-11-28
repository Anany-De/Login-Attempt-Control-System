# Login Attempt Control System
Python 3 educational command-line authentication demo. No external dependencies.

Run `python login.py` and create demo credentials. Three consecutive incorrect credential submissions lock the single account for 30 seconds. Successful authentication resets the counter. Enter `/quit` to exit.

Run `python -m unittest -v` for automated tests. Tests use an injected clock to simulate expiry without waiting.

Passwords are hashed using salted PBKDF2-HMAC-SHA256 (600,000 iterations). Credentials and lockout state are held in memory only; restarting clears them. This is a single-account demonstration, not production authentication. Production systems need persistent per-account state, rate limiting, secure account recovery, monitoring and MFA.
