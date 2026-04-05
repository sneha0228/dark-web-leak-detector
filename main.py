import time
from scraper import fetch_data
from detector import detect_threats
from alerts import send_alerts
from database import init_db, save_alert

def run_monitor():
    data = fetch_data()
    alerts, _ = detect_threats(data)

    for alert in alerts:
        save_alert(alert)

    send_alerts(alerts)

def main():
    print("🔍 Monitoring started...\n")
    init_db()

    while True:
        run_monitor()
        user_input = input("Press Enter to continue or type 'q' to quit: ")

        if user_input.lower() == 'q':
            break

if __name__ == "__main__":
    main()