# 🛡️ Hacker Hunter (Log Analysis System)

**Developer:** Hamidreza Khademizadeh  
**Version:** 1.2  
**Status:** Completed ✅

---

## 📖 Overview (معرفی پروژه)
**Hacker Hunter** is a security monitoring tool designed specifically for SOC (Security Operations Center) environments. It automates the analysis of server authentication logs to detect brute-force attacks and unauthorized access attempts in real-time.

This project demonstrates core cybersecurity concepts including:
- Log Parsing & Analysis
- Threat Detection Logic
- Automated Reporting
- Python Scripting for Security Automation

---

## 🚀 Features (قابلیت‌ها)
- **Log Ingestion:** Reads raw authentication logs simulates real-world server data.
- **Threat Detection:** Identifies failed login attempts and flags suspicious IP addresses.
- **Data Extraction:** Parses complex log strings to extract Attacker IP, Target User, and Timestamps.
- **Reporting:** Generates a clean, readable `alert_summary.txt` report for security analysts.

---

## 🛠️ Technology Stack (تکنولوژی‌های استفاده شده)
- **Language:** Python 3.14.0
- **Modules:** `datetime` (for timestamping), `os` (for file handling)
- **Environment:** VS Code

---

## 📂 Project Structure
```text
HackerHunter/
│
├── src/
│   └── analyzer.py       # The main security script
│
├── logs/
│   └── sample_auth.log   # Raw log data (Input)
│
├── reports/
│   └── alert_summary.txt # Generated Threat Report (Output)
│
└── README.md             # Project Documentation

## 💻 How to Run (راهنمای اجرا)
1. Clone the repository.
2. Navigate to the `src` folder.
3. Run the analyzer script:
   
```bash
   python analyzer.py
