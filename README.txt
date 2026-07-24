Email Automation
================

Sends an email using SMTP settings stored in a local `.env` file.

Requirements
------------
- Python 3.10 or newer

Setup and Run (Windows PowerShell)
----------------------------------
1. Open PowerShell in this folder.
2. Create a local virtual environment: `python -m venv .venv`
3. Activate it: `.\.venv\Scripts\Activate.ps1`
4. Install dependencies: `python -m pip install -r requirements.txt`
5. Copy `.env.example` to `.env` and fill in your SMTP settings.
6. Run: `python email_send.py`

Environment variables: `SMTP_HOST`, `SMTP_PORT`, `EMAIL_ADDRESS`, and
`EMAIL_PASSWORD`. Use an app password for Gmail.