import smtplib
from email.message import EmailMessage
from pathlib import Path


def load_env(path=None):
    env = {}
    env_path = Path(path) if path else Path(__file__).with_name(".env")

    if not env_path.exists():
        print(".env file not found.")
        return env

    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()

        # Ignore empty lines, comments, invalid lines
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)

        env[key.strip()] = value.strip().strip('"').strip("'")

    return env


def send_email(to, subject, message, settings):
    try:
        smtp_port = int(settings["SMTP_PORT"])
    except ValueError:
        print("SMTP_PORT must be a number.")
        return False

    email = EmailMessage()

    email["From"] = settings["EMAIL_ADDRESS"]
    email["To"] = to
    email["Subject"] = subject

    email.set_content(message)

    try:
        with smtplib.SMTP(settings["SMTP_HOST"], smtp_port, timeout=30) as server:
            server.starttls()
            server.login(settings["EMAIL_ADDRESS"], settings["EMAIL_PASSWORD"])
            server.send_message(email)

    except smtplib.SMTPAuthenticationError:
        print("Login failed. Check your email and App Password.")
        return False

    except (smtplib.SMTPException, OSError, TimeoutError) as error:
        print(f"Email failed: {error}")
        return False

    return True


def main():
    # Load environment variables from the local .env file.
    settings = load_env()

    required_keys = [
        "SMTP_HOST",
        "SMTP_PORT",
        "EMAIL_ADDRESS",
        "EMAIL_PASSWORD",
    ]

    for key in required_keys:
        if not settings.get(key):
            raise SystemExit(f"{key} is missing. Add it to your .env file.")

    to = input("Enter receiver's email address: ").strip()
    subject = input("Enter the subject: ")
    message = input("Enter the message: ")

    if not to:
        raise SystemExit("Receiver email address is required.")

    if send_email(to, subject, message, settings):
        print("Email sent successfully!")


if __name__ == "__main__":
    main()
