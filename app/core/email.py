import os
import smtplib

from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

EMAIL = os.getenv("EMAIL")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")


def send_email(subject: str, body: str, receiver_email: str):
    """
    Generic function to send an email.
    """

    message = MIMEText(body)

    message["Subject"] = subject
    message["From"] = EMAIL
    message["To"] = receiver_email

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(EMAIL, EMAIL_PASSWORD)
        server.sendmail(
            EMAIL,
            receiver_email,
            message.as_string()
        )


def send_welcome_email(receiver_email: str, full_name: str):
    """
    Send welcome email after successful registration.
    """

    subject = "Welcome to Smart Employee Management System"

    body = f"""
Hi {full_name},

Welcome to Smart Employee Management System.

Your account has been created successfully.

You can now login and start using the application.

Regards,
Admin Team
"""

    send_email(
        subject=subject,
        body=body,
        receiver_email=receiver_email
    )


def send_otp_email(receiver_email: str, otp: str):
    """
    Send OTP email for password reset.
    """

    subject = "Password Reset OTP"

    body = f"""
Hello,

Your OTP for password reset is:

{otp}

This OTP is valid for 10 minutes.

Do not share this OTP with anyone.

Regards,
Admin Team
"""

    send_email(
        subject=subject,
        body=body,
        receiver_email=receiver_email
    )