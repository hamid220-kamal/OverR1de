# OverR1de: Advanced Web Exploitation & Custom Tooling

**Developer:** Hamid Kamal (AI Developer & Security Researcher)

**Project OverR1de** is an advanced Web Application Security simulation and custom offensive tooling environment built to demonstrate complex vulnerability exploitation and Web Application Firewall (WAF) evasion.

## Overview
This repository contains two primary components:
1. **The Defenseless App:** A custom-built vulnerable Python (Flask) web application designed with a built-in WAF, Stored XSS, IDOR, and SQL Injection vulnerabilities.
2. **The Offensive Arsenal:** Custom Python-based hacking scripts developed to automatically scan, evade the WAF, and extract sensitive data without relying on third-party commercial tools.

## Features
*   **Web Application Firewall (WAF):** Actively filters basic malicious payloads.
*   **Vulnerabilities Implemented:**
    *   Error-Based & Boolean-Based SQL Injection (SQLi)
    *   Reflected & Stored Cross-Site Scripting (XSS)
    *   Insecure Direct Object Reference (IDOR)
    *   Session Fixation
*   **Custom Automated Scanner (`auto_scanner.py`):** Automatically attacks the application and deploys WAF evasion techniques.
*   **Custom Data Extractor (`sqli_extractor.py`):** Brute-forces and extracts the database credentials autonomously.

## Installation & Setup

1. **Install Requirements:**
   ```bash
   pip install flask requests
   ```

2. **Start the Vulnerable Server:**
   ```bash
   python app.py
   ```
   *The server will start on `http://127.0.0.1:5000`*

3. **Run the Automated Scanner:**
   Open a new terminal window and run:
   ```bash
   cd tools
   python auto_scanner.py
   ```

## Disclaimer
This project was developed strictly for educational and internship assessment purposes. All vulnerabilities are simulated in a controlled local environment. Do not use the custom tools against external servers without explicit written authorization.

## License
[MIT License](LICENSE)
