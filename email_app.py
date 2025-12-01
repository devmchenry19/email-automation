import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os


def send_my_email(sender_email, sender_password, recipient_list, subject_text, body_text, attachment_path=None):
    """
    Sends an email to multiple recipients with optional attachment

    Args:
        sender_email: Your email address
        sender_password: Your app-specific password (not regular password)
        recipient_list: List of recipient email addresses
        subject: Email subject line
        body: Email body content (can be HTML)
        attachment_path: Optional path to file to attach
    """

    # Creat messenge container
    message = MIMEMultipart()
    message['Form'] = sender_email
    message['To'] = ', '.join(recipient_list)
    message['Subject'] = subject_text

    # add body email
    message.attach(MIMEText(body_text, 'plain'))

    # Add attachment if provided

    if attachment_path and os.path.exists(attachment_path):
        with open(attachment_path, 'rb') as attachment:
            # create MIMEBase object
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(attachment.read())

        # Encode file in ASCII character
        encoders.encode_base64(part)

        # Add header with filename
        filename = os.path.basename(attachment_path)
        part.add_header('Content-Disposition',
                        f'attachment; filename={filename}')
        message.attach(part)

    # Convert message to string
    text = message.as_string()

    try:
        # Connect to Gmail's SMTP Server
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.ehlo()  # important
        server.starttls()  # Enable security
        server.ehlo()  # important

        # Login to email account
        server.login(sender_email, sender_password)

        # Send email
        server.sendmail(sender_email, recipient_list, text)
        print(
            f"\u2705 Email sent successfully to {len(recipient_list)} recipients!")

    except Exception as e:
        print(f"X Error sending email: {str(e)}")

    finally:
        server.quit()


# Example Usage
if __name__ == "__main__":
    # Email configuration
    SENDER = "nwamuohenryobinna@gmail.com"
    PASSWORD = "ckbb fqvv hlgl xxfp"   # Use app-specific password for Gmail

    recipients = [
        "nwamuohenryobinna@yahoo.com",
        "devmchenry19@gmail.com"
    ]

    subject_text = "Weekly Report - Automated"
    body_text = """
    Hello,
    
    This is an automated weekly report sent via Python.
    Please find the attached document.
    
    Best regards,
    Automation Bot
    """

    # Send email with attachment
    send_my_email(SENDER, PASSWORD, recipients,
                  subject_text, body_text, "report.pdf")
