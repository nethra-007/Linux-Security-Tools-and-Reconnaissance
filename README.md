# ReconLab — Controlled Reconnaissance Lab

A beginner-friendly, scope-restricted reconnaissance and security assessment project for Kali Linux.

ReconLab combines:
- Linux system inventory
- Private-network host discovery
- Nmap port and service enumeration
- DNS resolution for explicitly authorized domains
- JSON and HTML reporting
- Guided Wireshark, Burp Suite, and OWASP ZAP exercises

> **Authorization rule:** Use this project only on systems and domains you own or have explicit written permission to assess. The scanner rejects public IP addresses and public network ranges. DNS lookups require an explicit authorization flag and a domain listed in `config/authorized_domains.txt`.

## Project layout

```text
ReconLab/
├── reconlab/
│   ├── __init__.py
│   ├── cli.py
│   ├── scope.py
│   ├── scanner.py
│   ├── dns_tools.py
│   ├── inventory.py
│   └── report.py
├── config/
│   └── authorized_domains.txt
├── docs/
│   ├── LAB_SETUP.md
│   ├── WIRESHARK.md
│   ├── BURP_SUITE.md
│   ├── OWASP_ZAP.md
│   └── FINDINGS_TEMPLATE.md
├── tests/
│   └── test_scope.py
├── evidence/
├── reports/
├── .gitignore
├── LICENSE
└── requirements.txt
```

## Requirements

- Kali Linux (or another Debian-based Linux distribution)
- Python 3.10+
- Nmap
- Optional: Wireshark, Burp Suite Community Edition, OWASP ZAP
- Optional local vulnerable training app such as OWASP Juice Shop

Install Nmap:

```bash
sudo apt update
sudo apt install -y nmap
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

No third-party Python packages are required.

## Quick start

Check the local machine inventory:

```bash
python3 -m reconlab.cli inventory
```

Discover devices on a private lab subnet (example only — replace with your own isolated lab subnet):

```bash
python3 -m reconlab.cli scan --target 192.168.56.0/24 --authorized
```

Scan one private lab host for common TCP services:

```bash
python3 -m reconlab.cli scan --target 192.168.56.10 --ports 22,80,443,8000 --authorized
```

The target must be a private IPv4 address or private IPv4 network no larger than /24. You must confirm authorization with `--authorized`.

DNS resolution is limited to domains you add to `config/authorized_domains.txt`:

```bash
python3 -m reconlab.cli dns --domain lab.example --authorized
```

Replace `lab.example` with a domain you own/control or are explicitly authorized to assess. The example file intentionally contains no real target.

## Reports

Successful scans create:
- `reports/latest.json` — machine-readable findings
- `reports/latest.html` — human-readable report

Do not commit reports containing private addresses, hostnames, MAC addresses, usernames, or other sensitive information unless you have permission and have sanitized them.

## Safety controls

- Rejects public IP addresses and public CIDR ranges.
- Limits IPv4 network scans to /24 or smaller.
- Requires `--authorized` for network scans and DNS lookups.
- DNS queries only accept domains in the local allowlist.
- Uses Nmap host discovery or version detection; no exploit scripts, brute force, stealth options, or denial-of-service tests.
- Never scan networks you do not own or have explicit permission to assess.

## Suggested project workflow

1. Build an isolated host-only VirtualBox network.
2. Add a second lab VM or local training target.
3. Confirm the target's private IP address.
4. Run host discovery.
5. Run a limited TCP service scan.
6. Inspect traffic in Wireshark.
7. Test a local training web app with Burp Suite and ZAP.
8. Record only verified findings and recommendations.
9. Save sanitized screenshots in `evidence/`.
10. Generate the final report and push the project to GitHub.

See `docs/` for lab setup and tool-specific exercises.
