"""CLI IP enrichment tool using ipinfo.io and Shodan InternetDB."""

import ipaddress
import sys
import requests

ip_addy = input("Enter your IP address: ").strip()
try:
    ipaddress.ip_address(ip_addy)
except ValueError:
    print("This is not a valid IP format.")
    sys.exit(1)
print(f"Valid IP address: {ip_addy}\n")

# SOURCE 1 --- IPINFO.IO ---
print("--- IPINFO RESULTS ---")
ipinfo_url = f"https://ipinfo.io/{ip_addy}/json"
ipinfo_response = requests.get(ipinfo_url, timeout=5)

if ipinfo_response.status_code == 200:
    ipinfo_data = ipinfo_response.json()

    ip = ipinfo_data.get("ip", "N/A")
    org = ipinfo_data.get("org", "N/A")
    city = ipinfo_data.get("city", "N/A")
    country = ipinfo_data.get("country", "N/A")

    print(f"IP: {ip}")
    print(f"Org: {org}")
    print(f"City: {city}")
    print(f"Country: {country}\n")
else:
    print(f"ipinfo.io ERROR CODE: {ipinfo_response.status_code}\n")

# SOURCE 2 --- SHODAN INTERNETDB ---
print("--- SHODAN RESULTS ---")
shodan_url = f"https://internetdb.shodan.io/{ip_addy}"
shodan_response = requests.get(shodan_url, timeout=5)

if shodan_response.status_code == 200:
    shodan_data = shodan_response.json()

    ports = shodan_data.get("ports", [])
    hostnames = shodan_data.get("hostnames", [])
    tags = shodan_data.get("tags", [])
    vulns = shodan_data.get("vulns", [])

    print(f"Ports: {ports}")
    print(f"Hostnames: {hostnames}")
    print(f"Tags: {tags}")
    print(f"Vulns: {vulns}")
elif shodan_response.status_code == 404:
    print("No Shodan records found for this IP.")
else:
    print(f"Shodan ERROR CODE: {shodan_response.status_code}")
