import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

SENDER_EMAIL = "YOUR_EMAIL@gmail.com" 
APP_PASSWORD = "YOUR_APP_PASSWORD_HERE" 
RECEIVER_EMAIL = "YOUR_EMAIL@gmail.com" 

MY_LAT = 18.9894
MY_LONG = 73.1175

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
        
        return latitude, longitude
        
    except Exception as e:
        print(f" API ERROR: Failed to fetch ISS telemetry: {e}")
        return None

def is_iss_overhead(iss_lat, iss_long):
    """Calculates if the ISS is within a 5-degree bounding box of the sensor coordinates."""
    
    lat_in_range = (MY_LAT - 5) <= iss_lat <= (MY_LAT + 5)
    
    
    long_in_range = (MY_LONG - 5) <= iss_long <= (MY_LONG + 5)
    
    return lat_in_range and long_in_range

def send_alert_email(subject, body):
    """Securely connects to the Gmail SMTP server to transmit automated alerts."""
    print(" Booting up SMTP email server connection...")
    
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
        print(f" Success! Overhead alert email blasted to {RECEIVER_EMAIL}")
        
    except Exception as e:
        print(" CRITICAL ERROR: Email failed to send.")
        print(f"Server response: {e}")
        
    finally:
        if 'server' in locals():
            server.quit()

if __name__ == "__main__":
    coordinates = get_iss_location()
    
    if coordinates:
        iss_lat, iss_long = coordinates
        print(f" ISS Target Acquired. Lat: {iss_lat}, Lon: {iss_long}")
        print("s Calculating coordinate intercept trajectory...")
        
        # The Master Trigger
        if is_iss_overhead(iss_lat, iss_long):
            print(" ALERT: ISS IS CURRENTLY OVERHEAD. INITIATING EMAIL SEQUENCE.")
            
            subject = " LOOK UP! ISS IS OVERHEAD"
            body = f"The automated space tracker confirms the ISS is in your geographic bounding box right now.\n\nISS Coordinates:\nLatitude: {iss_lat}\nLongitude: {iss_long}"
            
            send_alert_email(subject, body)
        else:
            print(" ISS is not in range. Bot returning to standby mode.")


