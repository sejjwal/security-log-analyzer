# 🔐 Security Log Analyzer — Mini SIEM

**A Python-based Security Information and Event Management (SIEM) project for SSH authentication log analysis, suspicious login detection and brute-force attack identification.**

\<p align="center">   \<a href="[https://security-log-analyzer-5t5tweulcuwiznxrtewmua.streamlit.app/](https://security-log-analyzer-5t5tweulcuwiznxrtewmua.streamlit.app/)">\<strong>🚀 Live Demo\</strong>\</a> |   \<a href="[https://github.com/sejjwal/security-log-analyzer](https://github.com/sejjwal/security-log-analyzer)">\<strong>💻 GitHub Repository\</strong>\</a> \</p>

---

## 📌 Project Overview

Security Log Analyzer is a lightweight Mini SIEM application designed to analyse SSH authentication logs, identify suspicious login patterns and generate security alerts.

The project simulates a basic Security Operations Centre (SOC) monitoring workflow by processing authentication events, tracking source IP addresses, detecting repeated failed login attempts and highlighting potentially compromised accounts.

It includes a Python-based detection engine and an interactive Streamlit dashboard for security event visualisation and analysis.

## 🚀 Live Application

**Try the deployed application:**

[https://security-log-analyzer-5t5tweulcuwiznxrtewmua.streamlit.app/](https://security-log-analyzer-5t5tweulcuwiznxrtewmua.streamlit.app/)

The application is hosted using Streamlit Community Cloud.

## ✨ Key Features

- SSH authentication log analysis.
- Failed and successful login detection.
- Source IP address tracking.
- Brute-force activity detection.
- Detection of successful logins following repeated failures.
- High and Critical severity security alerts.
- Authentication event analysis and visualisation.
- CSV and JSON security report generation.
- Interactive Streamlit dashboard.
- Automated unit testing.

## 🔍 Detection Capabilities

The detection engine analyses authentication events and identifies suspicious login behaviour.

| Scenario                                                  | Detection result |
| --------------------------------------------------------- | ---------------- |
| Five failed login attempts followed by a successful login | CRITICAL         |
| Five failed login attempts without a successful login     | HIGH             |
| Failed attempts below the configured threshold            | No alert         |

The application uses these scenarios to demonstrate basic brute-force detection and security alert classification.

## 📊 Dashboard

The interactive dashboard provides visibility into:

- Total authentication events.
- Failed and successful login attempts.
- Authentication activity.
- Security alert severity.
- Source IP address monitoring.
- Detailed security event information.

The dashboard is designed to make suspicious authentication activity easier to identify and investigate.

## 🛠️ Technology Stack

| Technology          | Purpose                              |
| ------------------- | ------------------------------------ |
| Python              | Core application and detection logic |
| Regular Expressions | Authentication log parsing           |
| Pandas              | Log and event data processing        |
| Streamlit           | Interactive security dashboard       |
| Matplotlib          | Data visualisation                   |
| JSON                | Structured report generation         |
| CSV                 | Report export                        |
| Git and GitHub      | Version control and project hosting  |

## 📁 Project Structure

```text
security-log-analyzer/
│
├── main.py
├── dashboard.py
├── requirements.txt
├── README.md
│
├── sample_logs/
│
├── reports/
│
├── screenshots/
│
└── tests/
    └── test_analyzer.py
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sejjwal/security-log-analyzer.git
cd security-log-analyzer
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate it:

**Linux / Kali Linux:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the log analyzer

```bash
python3 main.py
```

### 5. Launch the Streamlit dashboard

```bash
python -m streamlit run dashboard.py
```

Open the local application:

```text
http://localhost:8501
```

## 🧪 Testing

The project includes three automated unit tests covering its core detection scenarios.

| Test scenario                                         | Expected result |
| ----------------------------------------------------- | --------------- |
| Repeated failed logins followed by a successful login | Critical alert  |
| Repeated failed logins without a successful login     | High alert      |
| Failed login attempts below the threshold             | No alert        |

Run the tests:

```bash
python3 -m unittest discover -s tests -v
```

The test suite validates the core alert detection behaviour.

## 📸 Project Screenshots

Screenshots documenting the security dashboard, alert classifications, generated reports and automated test results are maintained in the `screenshots/` directory.

## 🔐 Security Use Case

This project demonstrates a simplified SOC monitoring workflow:

1. Collect SSH authentication log data.
2. Parse authentication events.
3. Identify failed and successful login attempts.
4. Track suspicious source IP addresses.
5. Detect repeated authentication failures.
6. Generate severity-based alerts.
7. Visualise security events through a dashboard.
8. Export analysis reports for further investigation.

## ⚠️ Limitations and Disclaimer

- This is an educational cybersecurity project, not a production SIEM solution.
- Detection is based on predefined authentication patterns and thresholds.
- Sample authentication logs are used for demonstration.
- The application does not provide real-time enterprise log ingestion or automated incident response.
- Detection results should be treated as indicators requiring further investigation.

## 👩‍💻 Author

**Sejjwal**

Cybersecurity | Security Operations | Python | SIEM

[GitHub Profile](https://github.com/sejjwal)


*Developed as an independent cybersecurity portfolio project to demonstrate Python-based security log analysis, brute-force detection and SOC monitoring concepts.*
