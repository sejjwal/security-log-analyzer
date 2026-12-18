# 🔐 Security Log Analyzer – Mini SIEM

A Python-based Security Log Analyzer that monitors SSH authentication logs, identifies suspicious login activity, and detects potential brute-force attacks.

## 📌 Project Overview

This project simulates a lightweight Security Information and Event Management (SIEM) tool. It analyses authentication logs and generates security alerts based on suspicious login patterns.

## 🚀 Features

- SSH authentication log analysis
- Failed and successful login detection
- Source IP address tracking
- Brute-force activity detection
- Detection of successful logins after repeated failures
- Critical and high-severity security alerts
- CSV and JSON report generation
- Interactive Streamlit security dashboard
- Automated unit tests

## 🛠️ Technologies Used

- Python
- Regular Expressions
- Pandas
- Streamlit
- Matplotlib
- JSON and CSV
- Git and GitHub

## 📊 Dashboard

The dashboard displays:
- Total authentication events
- Failed and successful logins
- Authentication activity
- Alert severity
- Source IP monitoring
- Security event details

## 📁 Project Structure

```text
security-log-analyzer/
├── main.py
├── dashboard.py
├── requirements.txt
├── README.md
├── sample_logs/
├── reports/
├── screenshots/
└── tests/
    └── test_analyzer.py
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/sejjwal/security-log-analyzer.git
cd security-log-analyzer
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the analyzer:

```bash
python3 main.py
```

Launch the dashboard:

```bash
streamlit run dashboard.py
```

Run automated tests:

```bash
python3 -m unittest discover -s tests -v
```

## 🧪 Testing

Three automated unit tests currently validate:
- Critical security alert detection
- High-severity alert detection
- Suppression of alerts below the configured threshold

## 📸 Project Screenshots

### Security Operations Dashboard
![SOC Dashboard](screenshots/soc-dashboard.png)

### Critical Security Alert
![Critical Alert](screenshots/Critical-alert.png)

### Security Reports
![Security Reports](screenshots/security-reports.png)

### Automated Test Results
![Test Results](screenshots/test-result.png)

## ⚠️ Disclaimer

This is an educational cybersecurity project using sample authentication logs. It is not a production SIEM solution.

## 👩‍💻 Author

**Sejjwal**

Cybersecurity | Security Operations | Python | SIEM
