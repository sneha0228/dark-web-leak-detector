from datetime import datetime
from colorama import Fore, Style, init
import smtplib
from config import EMAIL_ALERT, SENDER_EMAIL, SENDER_PASSWORD, RECEIVER_EMAIL

init()

def send_email(alert):
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)

        message = f"Subject: Dark Web Alert\n\n{alert}"
        server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, message)

        server.quit()
    except Exception as e:
        print("Email failed:", e)

def send_alerts(alerts):
    if not alerts:
        print(Fore.GREEN + "No threats detected." + Style.RESET_ALL)
        return

    with open("logs/alerts.log", "a", encoding="utf-8") as log:
        for alert in alerts:
            timestamp = datetime.now()
            log_entry = f"{timestamp} - {alert}"

            print(Fore.RED + log_entry + Style.RESET_ALL)
            log.write(log_entry + "\n")

            if EMAIL_ALERT:
                send_email(log_entry)