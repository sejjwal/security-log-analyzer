
import re
import csv
import json
from datetime import datetime, timedelta
from collections import defaultdict
from pathlib import Path

LOG_FILE = Path("sample_logs/auth.log")
REPORT_DIR = Path("reports")

THRESHOLD = 5
TIME_WINDOW = timedelta(minutes=5)

REPORT_DIR.mkdir(exist_ok=True)

events = []

FAILED_PATTERN = re.compile(
    r"Failed password for (?:invalid user )?(\S+) from ([\d.]+)"
)

SUCCESS_PATTERN = re.compile(
    r"Accepted password for (\S+) from ([\d.]+)"
)


def analyze_logs():
    with LOG_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            
            try:
                timestamp = datetime.strptime(
                    f"{datetime.now().year} {line[:15]}",
                    "%Y %b %d %H:%M:%S"
                )
            except ValueError:
                continue

            failed = FAILED_PATTERN.search(line)
            success = SUCCESS_PATTERN.search(line)

            if failed:
                events.append({
                    "type": "FAILED_LOGIN",
                    "username": failed.group(1),
                    "ip": failed.group(2),
                    "timestamp": timestamp.isoformat(),
                    "message": line.strip()
                })

            elif success:
                events.append({
                    "type": "SUCCESSFUL_LOGIN",
                    "username": success.group(1),
                    "ip": success.group(2),
                    "timestamp": timestamp.isoformat(),
                    "message": line.strip()
                })


def detect_threats():
    failures = defaultdict(list)
    successes = defaultdict(list)
    alerts = []

    for event in events:
        timestamp = datetime.fromisoformat(event["timestamp"])
        ip = event["ip"]

        if event["type"] == "FAILED_LOGIN":
            failures[ip].append((timestamp, event["username"]))

        else:
            successes[ip].append((timestamp, event["username"]))

    for ip, attempts in failures.items():
        attempts.sort()

        suspicious_windows = []

        for index, (start, username) in enumerate(attempts):
            window = [
                item for item in attempts[index:]
                if item[0] - start <= TIME_WINDOW
            ]

            if len(window) >= THRESHOLD:
                suspicious_windows.append(window)

        if not suspicious_windows:
            continue

        first_window = suspicious_windows[0]
        start_time = first_window[0][0]
        end_time = first_window[THRESHOLD - 1][0]

        successful_after = [
            item for item in successes[ip]
            if start_time <= item[0] <= end_time + TIME_WINDOW
        ]

        severity = "CRITICAL" if successful_after else "HIGH"

        alerts.append({
            "severity": severity,
            "ip": ip,
            "alert": (
                "Successful login after repeated failures"
                if successful_after
                else "Possible brute-force activity"
            ),
            "failed_attempts": len(first_window),
            "time_window": "5 minutes",
            "successful_login_detected": bool(successful_after)
        })

    return alerts


def generate_reports(alerts):
    with open(REPORT_DIR / "login_events.csv",
              "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "type", "username", "ip", "timestamp", "message"
            ]
        )

        writer.writeheader()
        writer.writerows(events)

    with open(REPORT_DIR / "security_alerts.json",
              "w", encoding="utf-8") as file:
        json.dump(alerts, file, indent=4)


def main():
    print("=" * 55)
    print("       SECURITY LOG ANALYZER - MINI SIEM")
    print("=" * 55)

    analyze_logs()

    alerts = detect_threats()

    failed_ips = {
        event["ip"] for event in events
        if event["type"] == "FAILED_LOGIN"
    }

    print(f"\nTotal events: {len(events)}")
    print(f"Failed-login source IPs: {len(failed_ips)}")
    print(f"Security alerts: {len(alerts)}")

    print("\n--- SECURITY ALERTS ---")

    for alert in alerts:
        print(f"\n[{alert['severity']}] {alert['ip']}")
        print(f"Alert: {alert['alert']}")
        print(f"Failed attempts: {alert['failed_attempts']}")
        print(f"Time window: {alert['time_window']}")

    generate_reports(alerts)

    print("\nReports generated successfully!")


if __name__ == "__main__":
    main()
