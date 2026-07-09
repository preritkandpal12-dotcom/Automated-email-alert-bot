import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


SENDER_EMAIL = "YOUR_EMAIL@gmail.com" 
APP_PASSWORD = "YOUR_APP_PASSWORD_HERE" 
RECEIVER_EMAIL = "YOUR_EMAIL@gmail.com"

def send_alert_email(subject, body):
    """Securely connects to the Gmail SMTP server to transmit automated alerts."""
    print("Booting up SMTP email server connection...")
    
    msg = MIMEMultipart()
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECEIVER_EMAIL
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))
    
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls() 
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.send_message(msg)
        print(f" Success! Alert email blasted to {RECEIVER_EMAIL}")
        
    except Exception as e:
        print(" CRITICAL ERROR: Email failed to send.")
        print(f"Server response: {e}")
        
    finally:
        if 'server' in locals():
            server.quit()

if __name__ == "__main__":
    test_subject = " ISS TRACKER ACTIVATED"
    test_body = "The automated SMTP mail engine is fully initialized and authorized to broadcast."
    send_alert_email(test_subject, test_body)




