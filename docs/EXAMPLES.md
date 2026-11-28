# Live examples

Open `docs/index.html` in a browser after cloning the repository. No dependencies required. Demo username: `admin`, password: `Admin@123`.

1. Enter the correct credentials: access granted.
2. Restart the demo and enter a wrong password twice: 2 then 1 attempts remain.
3. Enter a wrong password a third time: account locked, with a real 30-second countdown.
4. Wait until the countdown expires: inputs are enabled again.
5. Enter the correct credentials: access granted.

The restart button intentionally resets the browser simulation. This is not a production authentication service. The Python implementation uses salted password hashes and a monotonic clock; run `python login.py` and `python -m unittest -v` from the repository root.

To host the demo, enable GitHub Pages in repository Settings > Pages, choose Deploy from a branch, then main and /docs.
