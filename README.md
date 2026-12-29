# 🔍 Python TCP Port Scanner

A simple TCP port scanner built with Python's built-in `socket` module to identify the status of common network ports.

## Features

- Scans 10 predefined TCP ports.
- Identifies open and closed ports.
- Handles connection timeouts.
- Detects common network and socket errors.
- Uses socket context managers for resource management.

## Technologies

- Python
- Socket Programming
- TCP/IP Networking

## Ports Scanned

| Service | Port |
|---|---:|
| FTP | 21 |
| SSH | 22 |
| Telnet | 23 |
| SMTP | 25 |
| DNS | 53 |
| HTTP | 80 |
| HTTPS | 443 |
| MySQL | 3306 |
| RDP | 3389 |
| HTTP-ALT | 8080 |

## Usage

Run the script:

```bash
python port_scanner.py
```

No external Python libraries are required.

## Port States

- **Open:** A service is accepting TCP connections.
- **Closed:** No service is listening on the target port.
- **Filtered / No Response:** The connection timed out; filtering or network issues may be responsible.

## Purpose

This project was created as a hands-on cybersecurity learning exercise to practice Python socket programming, TCP connections, and basic network reconnaissance.

## Disclaimer

For educational purposes only. Scan only systems you own or have explicit permission to test.
