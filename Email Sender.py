#70th github project --> Email Sender
print('----------Email Sender----------')
import smtplib
from email.message import EmailMessage


def send_email(sender, password, receiver, subject, body):
    msg = EmailMessage()
    msg.set_content(body)
    msg['Subject'] = subject
    msg['From'] = sender
    msg['To'] = receiver

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(sender, password)
            smtp.send_message(msg)
        print("Email sent successfully!")
    except smtplib.SMTPAuthenticationError:
        print("Authentication failed. Check your email and App Password.")
    except Exception as e:
        print(f"Failed to send email: {e}")


def main():
    print("EMAIL SENDER")
    
    sender = input("Your email (e.g., you@gmail.com): ").strip()
    password = input("App password: ").strip()
    receiver = input("Receiver's email: ").strip()
    subject = input("Subject: ").strip()
    body = input("Message body: ").strip()

    send_email(sender, password, receiver, subject, body)

main()