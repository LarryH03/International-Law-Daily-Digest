
import os
import smtplib
from email.message import EmailMessage


def send_test_email():
    """Send a test email using our Gmail account."""

    email_address = os.environ["EMAIL_ADDRESS"]
    app_password = os.environ["EMAIL_APP_PASSWORD"]

    message = EmailMessage()
    message["Subject"] = "International Law Daily - Email Test"
    message["From"] = email_address
    message["To"] = "laurencehall09@gmail.com"

    message.set_content(
        """
Hello,

This is a test email from International Law Daily.

Our Python monitoring system has successfully connected
to Gmail and sent this message through GitHub Actions.

Email delivery is working!

International Law Daily
        """
    )

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(email_address, app_password)
        server.send_message(message)

    print("Test email sent successfully!")


if __name__ == "__main__":
    send_test_email()
