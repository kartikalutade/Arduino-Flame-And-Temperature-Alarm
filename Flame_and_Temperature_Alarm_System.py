import serial
import time
import smtplib
import os

from email.message import EmailMessage

# Arduino connection
arduino = serial.Serial(
    port="COM6",
    baudrate=9600,
    timeout=3
)

time.sleep(2)

# Gmail credentials
sender_email = os.environ.get("GMAIL_USER")
app_password = os.environ.get("GMAIL_APP_PASSWORD")

# Email receiver
receiver_email = "abhijeetlutade@gmail.com"

# Temperature limits
HIGH_LIMIT = 30
NORMAL_MIN = 18
NORMAL_MAX = 29

# Alert status
alert_sent = False
flame_alert_sent = False


def send_email(subject, message):

    msg = EmailMessage()

    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver_email

    msg.set_content(message)

    # Gmail connection
    with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as server:

        server.ehlo()
        server.starttls()
        server.ehlo()

        server.login(sender_email, app_password)
        server.send_message(msg)

    print("Email sent successfully!")


# Check credentials
if not sender_email or not app_password:
    raise ValueError("Gmail credentials are missing.")

print("Temperature and Humidity monitoring started...")
print("High temperature limit:", HIGH_LIMIT, "C")
print("Normal temperature range:", NORMAL_MIN, "-", NORMAL_MAX, "C")


try:

    while True:

        data = arduino.readline().decode(
            "utf-8", errors="ignore"
        ).strip()

        if not data or data == "ERROR":
            continue

        try:

            # Separate temperature and humidity readings
            values = data.split(",")

            temperature = float(values[0])
            humidity = float(values[1])
            flame = int(values[2])

            # Display both readings in VS Code terminal
            print("--------------------------------")
            print("Temperature:", temperature, "C")
            print("Humidity:", humidity, "%")
            print("Flame:", flame)
            print("--------------------------------")

            # FLAME DETECTED ALERT
            if flame == 1 and not flame_alert_sent:

                print("Flame detected!")

                send_email(
                    "Flame Detected!",
                    f"Flame Alert!\n\n"
                    f"Current Temperature: {temperature} C\n"
                    f"Current Humidity: {humidity}%\n\n"
                    f"Please check the monitoring system."
                )

                flame_alert_sent = True

            # NORMAL FLAME ALERT
            elif flame == 0 and flame_alert_sent:

                print("Flame has been extinguished!")

                send_email(
                    "Flame Extinguished!",
                    f"Flame has been extinguished.\n\n"
                    f"Current Temperature: {temperature} C\n"
                    f"Current Humidity: {humidity}%\n\n"
                    f"The monitoring system is back to normal."
                )

                flame_alert_sent = False

            # HIGH TEMPERATURE ALERT
            if temperature > HIGH_LIMIT and not alert_sent:

                print("High temperature detected!")

                send_email(
                    "High Temperature Alert!",
                    f"Temperature Alert!\n\n"
                    f"Current Temperature: {temperature} C\n"
                    f"Current Humidity: {humidity}%\n\n"
                    f"Temperature has exceeded 30 C.\n"
                    f"Please check the monitoring system."
                )

                alert_sent = True

            # NORMAL TEMPERATURE ALERT
            elif NORMAL_MIN <= temperature <= NORMAL_MAX and alert_sent:

                print("Temperature has returned to normal!")

                send_email(
                    "Temperature Back to Normal!",
                    f"Temperature is now back to normal.\n\n"
                    f"Current Temperature: {temperature} C\n"
                    f"Current Humidity: {humidity}%\n\n"
                    f"Normal temperature range: 18 C to 29 C.\n"
                    f"The monitoring system is back to normal."
                )

                alert_sent = False

        except (ValueError, IndexError):

            print("Invalid sensor reading:", data)

except KeyboardInterrupt:

    print("\nMonitoring stopped.")

finally:

    arduino.close()
