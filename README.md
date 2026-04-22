# mitosis-demo-target

Deliberately-vulnerable small multi-stack codebase used as the **target repo**
for Mitosis DD demos. The Python `app/auth.py` file contains textbook
security vulnerabilities (SQL injection, hardcoded JWT secret, MD5 password
hashing, JWT signature-verify disabled) so the demo's autonomous agent
reliably decides to deep-analyze it.

**DO NOT USE ANY OF THIS CODE IN PRODUCTION.**

Stacks represented:
- Python (Flask) — `app/`
- JavaScript (Next.js) — `frontend/`
- Docker — `Dockerfile`
- GitHub Actions — `.github/workflows/ci.yml`
