# OWASP Top 10 Fixes

This repository contains a small Flask application with 5 deliberate 
security flaws (`app_before.py`), the fixed version (`app_after.py`), 
and tests proving each flaw is closed (`test_fixes.py`).

## How to run
1. Install dependencies: `pip install flask bcrypt markupsafe`
2. Run the tests: `python -m unittest test_fixes.py`
3. Run the app: `python app_after.py`

## Flaws fixed

| # | Flaw | Before | After |
|---|------|--------|-------|
| 1 | Hardcoded credentials | Admin username/password written directly in source code | Read from environment variables; password stored as a hash, never plain text |
| 2 | SQL Injection | User input directly concatenated into SQL query string | Parameterized query (`?` placeholder) used instead |
| 3 | Cross-Site Scripting (XSS) | User input inserted into HTML without escaping | Input is escaped using `markupsafe.escape()` before rendering |
| 4 | Passwords stored in plain text | Password saved to database exactly as entered | Password hashed with `bcrypt` before storing |
| 5 | Debug mode enabled | `app.run(debug=True)` exposes stack traces and allows code execution | Changed to `app.run(debug=False)` |

## Notes and decisions
- A small Flask app was built specifically for this task so each flaw 
  and fix could be shown clearly and matched one-to-one with a test.
- Each fix was chosen based on the standard OWASP recommendation for 
  that vulnerability category (Injection, Broken Authentication, 
  Sensitive Data Exposure, Security Misconfiguration).
- Tests in `test_fixes.py` check that each flaw's corrected behaviour 
  is present (parameterized query, escaped output, hashed password, 
  debug disabled, no hardcoded secret).
