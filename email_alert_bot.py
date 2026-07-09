import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


SENDER_EMAIL = "YOUR_EMAIL@gmail.com" 
APP_PASSWORD = "YOUR_APP_PASSWORD_HERE" 
RECEIVER_EMAIL = "YOUR_EMAIL@gmail.com"

def get_iss_location():
    """Queries the live space API and returns the current (latitude, longitude) of the ISS."""
    url = "http://api.open-notify.org/iss-now.json"
    
    try:
        print(" Connecting to space telemetry API...")
        response = requests.get(url)
        response.raise_for_status() 
        
        data = response.json()
        latitude = float(data["iss_position"]["latitude"])
        longitude = float(data["iss_position"]["longitude"])
        
        print(f" ISS Found! Lat: {latitude}, Lon: {longitude}")
        return latitude, longitude
        
    except Exception as e:
        print(f" API ERROR: Failed to fetch ISS telemetry: {e}")
        return None

def send_alert_email(subject, body):
    """Securely connects to the Gmail SMTP server to transmit automated alerts."""
    print("🔄 Booting up SMTP email server connection...")
    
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
    coordinates = get_iss_location()
    
    if coordinates:
        lat, lon = coordinates
        test_subject = " ISS SENSOR ONLINE"
        test_body = f"The sensor successfully fetched live space data.\nISS Current Coordinates:\nLatitude: {lat}\nLongitude: {lon}"
        send_alert_email(test_subject, test_body)



