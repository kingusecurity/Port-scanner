# Port Scanner

A beginner-friendly cybersecurity networking tool built with Python that scans TCP ports, detects open services, and performs basic banner grabbing.

This project was created to practice:
- Python networking
- cybersecurity fundamentals
- reconnaissance techniques
- socket programming
- Git & GitHub workflow

---

# Features

## Port Scanning
- Scan TCP ports
- Detect open ports
- Custom port range scanning
- Fast timeout handling

## Hostname Resolution
- Scan IP addresses
- Scan domain names
- Automatic DNS resolution

## Banner Grabbing
- Attempts service fingerprinting
- Detects banners from open services
- Displays server information

## Logging System
- Saves scan results
- Records timestamps
- Stores detected open ports

## User Interface
- Colored terminal output
- Menu-driven interface
- Beginner-friendly design

---

# Technologies Used

- Python 3
- socket
- colorama
- datetime

---

# Project Structure

```text
port-scanner/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
├── scan_log.txt
└── screenshots/
```

---

# Installation

## 1. Clone Repository

```bash
git clone https://github.com/kingusecurity/port-scanner.git
```

## 2. Navigate Into Project

```bash
cd port-scanner
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Requirements

Current dependency:

```text
colorama
```

Install using:

```bash
pip install -r requirements.txt
```

---

# How To Run

Run the tool using:

```bash
python main.py
```

---

# Menu Options

```text
1. Scan Target
2. Exit
```

---

# Example Usage

## Example Scan

Input:

```text
Target: scanme.nmap.org
Start Port: 20
End Port: 100
```

Example Output:

```text
[OPEN] Port 22
Banner: SSH-2.0-OpenSSH_6.6.1p1

[OPEN] Port 80
Banner: Apache/2.4
```

---

# Concepts Practiced

## Cybersecurity Concepts
- Reconnaissance
- Enumeration
- TCP networking
- Service fingerprinting
- Banner grabbing
- Attack surface analysis

## Python Concepts
- Socket programming
- Functions
- Loops
- Exception handling
- Dictionaries
- Networking basics

---

# Logging System

The tool automatically creates:

```text
scan_log.txt
```

Example log entries:

```text
[2025-08-18 21:10:22] OPEN Port 22
[2025-08-18 21:10:24] Banner on Port 22: SSH-2.0-OpenSSH_6.6.1p1
```

---

# Safety Notice

This tool is intended ONLY for:
- educational purposes
- lab environments
- systems you own
- systems you have permission to test

Unauthorized scanning may violate laws or policies.

---

# Future Improvements

Planned upgrades:
- Multithreaded scanning
- Faster scanning engine
- Service version detection
- OS fingerprinting
- Export scan reports
- Nmap-style output
- GUI version

---

# Screenshot

Add screenshots inside:

```text
screenshots/
```

Example:

```markdown
![Tool Screenshot](screenshots/tool.png)
```

---

# Learning Purpose

This project is designed for:
- cybersecurity beginners
- networking students
- Python beginners
- GitHub portfolio building

---

# Author

GitHub:
https://github.com/kingusecurity

---

# License

This project is open-source and free to use for educational purposes.