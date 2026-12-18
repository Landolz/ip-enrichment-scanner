# IP Enrichment Scanner

A lightweight Python CLI tool for fast SOC IP triage. Validates IPv4/IPv6 input and queries multiple free threat-intelligence and enrichment sources in a single terminal report.

## Features

- **Strict IP Validation:** Sanitizes whitespace and validates IPv4/IPv6 format using Python's built-in `ipaddress` module before making any network calls.
- **ASN & Geolocation (`ipinfo.io`):** Pulls organization/ASN, city, and country.
- **Attack Surface (`Shodan InternetDB`):** Pulls open ports, hostnames, tags, and known CVEs (`vulns`) with no API key required.
- **Resilient Error Handling:** Gracefully handles missing JSON fields (`N/A`), HTTP errors, and Shodan `404` responses (IPs with no open ports on record) without crashing.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
python ip_scanner.py
```

### Example Output

```text
Enter your IP address: 8.8.8.8
Valid IP address: 8.8.8.8

--- IPINFO RESULTS ---
IP: 8.8.8.8
Org: AS15169 Google LLC
City: Mountain View
Country: US

--- SHODAN RESULTS ---
Ports: [53, 443]
Hostnames: ['dns.google']
Tags: ['pqc']
Vulns: []
```

## Roadmap

- [ ] Refactor sources into modular functions (`validate_ip`, `check_ipinfo`, `check_shodan`)
- [ ] Add AbuseIPDB enrichment (API key via `.env`)
- [ ] Add VirusTotal & Spur lookups
- [ ] Support batch IP scanning & CLI arguments
