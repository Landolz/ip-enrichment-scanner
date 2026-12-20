# ==============================================================================
# COMMIT 2 ASSIGNMENT: Refactor ip_scanner.py into Modular Functions
# ==============================================================================
#
# GOAL:
# Move your working gatekeeper, ipinfo.io lookup, and Shodan lookup into
# 3 separate, reusable functions that RETURN clean dictionaries instead of
# just printing inline.
#
# REQUIREMENTS:
# 1. Define `validate_ip(raw_ip)`:
#    - Takes a raw string `raw_ip` as its parameter.
#    - Strips leading/trailing whitespace.
#    - Validates it with `ipaddress.ip_address(...)` inside `try`/`except ValueError`.
#    - If invalid: print an error message and call `sys.exit(1)`.
#    - If valid: `return` the cleaned IP string.
#
# 2. Define `check_ipinfo(ip)`:
#    - Takes a validated `ip` string as its parameter.
#    - Queries `https://ipinfo.io/{ip}/json` with `timeout=5`.
#    - If status code is 200:
#        - Unpack the JSON and `return` a dictionary containing:
#          "ip", "org", "city", and "country" (each using `.get(..., "N/A")`).
#    - Else:
#        - `return` a dictionary with an "error" key showing the status code
#          (e.g., {"error": ...}).
#
# 3. Define `check_shodan(ip)`:
#    - Takes a validated `ip` string as its parameter.
#    - Queries `https://internetdb.shodan.io/{ip}` with `timeout=5`.
#    - If status code is 200:
#        - Unpack the JSON and `return` a dictionary containing:
#          "ports", "hostnames", "tags", and "vulns" (using `.get(..., [])`).
#    - Elif status code is 404:
#        - `return` a dictionary noting no records were found
#          (e.g., {"status": "No Shodan records found"}).
#    - Else:
#        - `return` a dictionary with an "error" key showing the status code.
#
# 4. Call all 3 functions at the bottom of the script:
#    - Prompt the user for an IP with `input(...)` (we'll swap this for
#      `argparse` CLI flags in Commit 3!).
#    - Pass their input into `validate_ip(...)` and save the returned clean IP.
#    - Pass that clean IP into `check_ipinfo(...)` and `check_shodan(...)` and
#      save each returned dictionary in its own variable.
#    - Print both returned results cleanly!
#
# TEST CASES:
# - "  8.8.8.8  " -> Returns & prints both ipinfo and Shodan dicts cleanly
# - "192.168.1.1" -> ipinfo shows N/A fields; Shodan returns the 404 status dict
# - "balls"       -> validate_ip catches it and exits with code 1
# ==============================================================================
import ipaddress
import sys
import requests

# 1. BUILD the function first (cleaning happens INSIDE!)
def validate_ip(raw_ip):
    clean_raw_ip = raw_ip.strip()
    try:
        ipaddress.ip_address(clean_raw_ip)
    except ValueError:
        print("This is not a valid IP format.")
        sys.exit(1)
    return clean_raw_ip

# Write check_ipinfo(ip) here
def check_ipinfo(ip):
    url = f"https://ipinfo.io/{ip}/json"
    response = requests.get(url, timeout=5)
    if response.status_code == 200:
        data = response.json()
        return {
            "ip": data.get("ip", "N/A"),
            "org": data.get("org", "N/A"),
            "city": data.get("city", "N/A"),
            "country": data.get("country", "N/A"),
        }
    else:
        return {"error": f"Status code {response.status_code}"}

# Write check_shodan(ip)
def check_shodan(ip):
    url = f"https://internetdb.shodan.io/{ip}"
    response = requests.get(url, timeout=5)
    if response.status_code == 200:
        data = response.json()
        return {
            "ports": data.get("ports", []),
            "hostnames": data.get("hostnames", []),
            "tags": data.get("tags", []),
            "vulns": data.get("vulns", []),
        }
    elif response.status_code == 404:
        return {"status": "No Shodan records found"}
    else:
        return {"error": f"Status code {response.status_code}"}

# 2. USE the function below it
raw_ip = input("Type your IP: ")
ip_addy = validate_ip(raw_ip)
print(f"Valid IP: {ip_addy}")
ip_info = check_ipinfo(ip_addy)
ip_shodan = check_shodan(ip_addy)
print (ip_info)
print(ip_shodan)