import hashlib
import secrets
import string
import json
import re
import os
import platform
import shutil
import ipaddress
import socket
from pathlib import Path

def password_generator():
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    print("Password:", ''.join(secrets.choice(chars) for _ in range(24)))

def password_strength():
    p = input("Sample password: ")
    checks = [
        len(p) >= 12,
        any(c.isupper() for c in p),
        any(c.islower() for c in p),
        any(c.isdigit() for c in p),
        any(c in string.punctuation for c in p)
    ]
    print("Checks passed:", sum(checks), "/ 5")

def password_entropy():
    p = input("Sample password: ")
    pool = sum([
        26 if any(c.islower() for c in p) else 0,
        26 if any(c.isupper() for c in p) else 0,
        10 if any(c.isdigit() for c in p) else 0,
        32 if any(c in string.punctuation for c in p) else 0
    ])
    entropy = len(p) * __import__('math').log2(pool) if pool else 0
    print("Estimated entropy:", round(entropy, 2), "bits")

def random_token():
    print(secrets.token_urlsafe(32))

def sha3_hash():
    print(hashlib.sha3_256(input("Text: ").encode()).hexdigest())

def sha384_hash():
    print(hashlib.sha384(input("Text: ").encode()).hexdigest())

def file_size():
    p = Path(input("File: ").strip())
    if p.is_file():
        print("Size:", p.stat().st_size, "bytes")
    else:
        print("File not found")

def disk_usage():
    total, used, free = shutil.disk_usage(".")
    print("Total:", total // (1024**3), "GB")
    print("Used:", used // (1024**3), "GB")
    print("Free:", free // (1024**3), "GB")

def system_platform():
    print("System:", platform.system())
    print("Version:", platform.version())
    print("Architecture:", platform.machine())
    print("Python:", platform.python_version())

def directory_count():
    p = Path(input("Directory: ").strip())
    if not p.is_dir():
        print("Directory not found")
        return
    files = sum(x.is_file() for x in p.iterdir())
    folders = sum(x.is_dir() for x in p.iterdir())
    print("Files:", files, "Folders:", folders)

def ip_validator():
    value = input("Enter an IP address: ")
    try:
        print("Valid IP:", ipaddress.ip_address(value))
    except ValueError:
        print("Invalid IP address")

def ip_type():
    try:
        ip = ipaddress.ip_address(input("IP: "))
        print("Version:", ip.version)
        print("Private:", ip.is_private)
        print("Loopback:", ip.is_loopback)
        print("Multicast:", ip.is_multicast)
    except ValueError:
        print("Invalid IP")

def domain_validator():
    domain = input("Domain: ").strip().lower()
    valid = bool(re.fullmatch(
        r'(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}',
        domain
    ))
    print("Valid domain format" if valid else "Invalid domain format")

def dns_lookup():
    domain = input("Domain you own or are authorized to check: ")
    try:
        print("Resolved address:", socket.gethostbyname(domain))
    except socket.gaierror:
        print("DNS lookup failed")

def json_sort():
    try:
        obj = json.loads(input("JSON: "))
        print(json.dumps(obj, sort_keys=True, indent=4))
    except json.JSONDecodeError:
        print("Invalid JSON")

def json_minify():
    try:
        obj = json.loads(input("JSON: "))
        print(json.dumps(obj, separators=(',', ':')))
    except json.JSONDecodeError:
        print("Invalid JSON")

def slug_creator():
    text = input("Text: ").lower()
    print(re.sub(r'[^a-z0-9]+', '-', text).strip('-'))

def palindrome_check():
    text = re.sub(r'[^a-z0-9]', '', input("Text: ").lower())
    print("Palindrome" if text == text[::-1] else "Not palindrome")

def word_frequency():
    from collections import Counter
    words = input("Text: ").lower().split()
    print(Counter(words).most_common())

def date_time():
    from datetime import datetime, timezone
    print("Local:", datetime.now().astimezone())
    print("UTC:", datetime.now(timezone.utc))

TOOLS = [
    ("Password Generator", password_generator),
    ("Password Checklist", password_strength),
    ("Password Entropy Estimator", password_entropy),
    ("Secure Random Token", random_token),
    ("SHA3-256 Generator", sha3_hash),
    ("SHA384 Generator", sha384_hash),
    ("File Size Checker", file_size),
    ("Disk Usage Viewer", disk_usage),
    ("System Platform Viewer", system_platform),
    ("Directory Counter", directory_count),
    ("IP Address Validator", ip_validator),
    ("IP Address Classifier", ip_type),
    ("Domain Format Validator", domain_validator),
    ("DNS Lookup", dns_lookup),
    ("JSON Key Sorter", json_sort),
    ("JSON Minifier", json_minify),
    ("URL Slug Creator", slug_creator),
    ("Palindrome Checker", palindrome_check),
    ("Word Frequency Counter", word_frequency),
    ("Date Time Viewer", date_time)
]

def main():
    print("\nCHETAN CYBER TOOLBOX | TOOLS 041-060")
    for i, (name, _) in enumerate(TOOLS, 41):
        print(f"{i:03} | {name}")

    while True:
        choice = input("\nTool number (0 Exit): ").strip()
        if choice == "0":
            break
        if not choice.isdigit() or not 41 <= int(choice) <= 60:
            print("Invalid choice")
            continue
        name, function = TOOLS[int(choice) - 41]
        print("\n", name)
        try:
            function()
        except (ValueError, OSError, TypeError) as e:
            print("Error:", e)

if __name__ == "__main__":
    main()
