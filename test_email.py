# Program Name: City Survey - Gmail SMTP Test

import os
import smtplib
import ssl

from dotenv import load_dotenv
from email.message import EmailMessage

load_dotenv()

try:
    message = EmailMessage()

    message["Subject"] = "City Survey - SMTP Test"
    message["From"] = os.getenv("MAIL_DEFAULT_SENDER")
    message["To"] = os.getenv("MAIL_USERNAME")

    message.set_content("""
Hello!

This is a test email from the City Survey and Management System.

Gmail SMTP configuration is working correctly.

Regards,
City Survey Project
""")

    with smtplib.SMTP(
        os.getenv("MAIL_SERVER"),
        int(os.getenv("MAIL_PORT", 587))
    ) as server:

        server.starttls(context=ssl.create_default_context())

        server.login(
            os.getenv("MAIL_USERNAME"),
            os.getenv("MAIL_PASSWORD")
        )

        server.send_message(message)

    print("Test email sent successfully!")

except Exception as error:
    print("Email test failed:", error)