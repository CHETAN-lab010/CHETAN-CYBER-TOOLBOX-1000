import csv
import difflib
import ipaddress
import json
import mimetypes
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlparse

def csv_preview():
    p = input("CSV file path: ")
    try:
        with open(p, newline="", encoding="utf-8-sig") as f:
            for i, row in enumerate(csv.reader(f)):
                print(row)
                if i >= 9:
                    break
    except Exception as e:
        print("Error:", e)

def csv_columns():
    p = input("CSV file path: ")
    try:
        with open(p, newline="", encoding="utf-8-sig") as f:
            rows = list(csv.reader(f))
        if not rows:
            print("Empty CSV")
            return
        print("Columns:", len(rows[0]))
        for i, name in enumerate(rows[0]):
            print(i + 1, name)
    except Exception as e:
        print("Error:", e)

def xml_check():
    try:
        ET.parse(input("XML file path: "))
        print("XML is well-formed.")
    except Exception as e:
        print("XML error:", e)

def json_duplicate_keys():
    p = input("JSON file path: ")
    found = []
    def hook(pairs):
        d = {}
        for k, v in pairs:
            if k in d:
                found.append(k)
            d[k] = v
        return d
    try:
        with open(p, encoding="utf-8") as f:
            json.load(f, object_pairs_hook=hook)
        print("Duplicate keys:", found or "None")
    except Exception as e:
        print("Error:", e)

def regex_escape():
    s = input("Text: ")
    print(re.escape(s))

def text_diff():
    a = input("First text: ").splitlines()
    b = input("Second text: ").splitlines()
    print("".join(difflib.unified_diff(
        a, b, fromfile="first", tofile="second", lineterm="\n"
    )))

def email_format():
    s = input("Email to check: ").strip()
    pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
    print("Basic format looks valid." if re.fullmatch(pattern, s)
          else "Invalid basic email format.")

def phone_format():
    s = input("Phone number: ").strip()
    digits = re.sub(r"[\s()+-]", "", s)
    print("Looks like 10 digits." if re.fullmatch(r"\d{10}", digits)
          else "Not a 10-digit number.")

def subnet_info():
    try:
        n = ipaddress.ip_network(input("Network (example 192.168.1.0/24): "), strict=False)
        print("Network:", n)
        print("Netmask:", n.netmask)
        print("Broadcast:", n.broadcast_address)
        print("Total addresses:", n.num_addresses)
    except ValueError as e:
        print("Invalid network:", e)

def port_check():
    try:
        p = int(input("Port number: "))
        print("Valid port number." if 1 <= p <= 65535 else "Out of range.")
    except ValueError:
        print("Enter a whole number.")

def mime_lookup():
    p = input("Filename: ")
    print("MIME type:", mimetypes.guess_type(p)[0] or "Unknown")

def zip_test():
    p = input("ZIP file path: ")
    try:
        with zipfile.ZipFile(p) as z:
            bad = z.testzip()
            print("ZIP integrity OK." if bad is None else "Problem in: " + bad)
    except Exception as e:
        print("Error:", e)

def line_endings():
    p = Path(input("Text file path: "))
    try:
        data = p.read_bytes()
        crlf = data.count(b"\r\n")
        lf = data.count(b"\n") - crlf
        cr = data.count(b"\r") - crlf
        print("CRLF:", crlf, "LF:", lf, "CR:", cr)
    except Exception as e:
        print("Error:", e)

def csv_delimiter():
    p = input("CSV file path: ")
    try:
        sample = Path(p).read_text(encoding="utf-8-sig")[:4096]
        print("Detected delimiter:", repr(csv.Sniffer().sniff(sample).delimiter))
    except Exception as e:
        print("Could not detect:", e)

def markdown_headings():
    p = input("Markdown file path: ")
    try:
        for line in Path(p).read_text(encoding="utf-8").splitlines():
            if re.match(r"^\s{0,3}#{1,6}\s", line):
                print(line)
    except Exception as e:
        print("Error:", e)

def redact_text():
    s = input("Paste sample text (not real passwords): ")
    s = re.sub(r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b", "[EMAIL]", s)
    s = re.sub(r"\b\d{10}\b", "[PHONE]", s)
    s = re.sub(r"\b\d{12,19}\b", "[NUMBER]", s)
    print(s)

def url_scheme_check():
    s = input("URL: ").strip()
    try:
        u = urlparse(s)
        print("Scheme:", u.scheme or "Missing")
        print("Host:", u.hostname or "Missing")
        print("HTTPS:", u.scheme.lower() == "https")
        print("Note: This checks format only, not website safety.")
    except Exception as e:
        print("Error:", e)

def http_status_info():
    codes = {
        200: "OK - request succeeded",
        201: "Created",
        301: "Moved permanently",
        302: "Temporary redirect",
        400: "Bad request",
        401: "Authentication required",
        403: "Forbidden",
        404: "Not found",
        429: "Too many requests",
        500: "Internal server error",
        502: "Bad gateway",
        503: "Service unavailable"
    }
    try:
        n = int(input("HTTP status code: "))
        print(codes.get(n, "No description in this small offline list"))
    except ValueError:
        print("Enter a number.")

def common_text():
    a = input("First text: ")
    b = input("Second text: ")
    match = difflib.SequenceMatcher(None, a, b).find_longest_match(
        0, len(a), 0, len(b))
    print("Longest common section:", a[match.a:match.a + match.size])

def file_extension_report():
    p = Path(input("File path: "))
    print("Name:", p.name)
    print("Suffix:", p.suffix or "None")
    print("Stem:", p.stem)
    print("Exists:", p.exists())
    if p.exists() and p.is_file():
        print("Bytes:", p.stat().st_size)

TOOLS = [
    ("CSV preview", csv_preview),
    ("CSV column names", csv_columns),
    ("XML format checker", xml_check),
    ("JSON duplicate-key checker", json_duplicate_keys),
    ("Regex escape helper", regex_escape),
    ("Text difference viewer", text_diff),
    ("Email format checker", email_format),
    ("10-digit phone format checker", phone_format),
    ("IP subnet information", subnet_info),
    ("Port number validator", port_check),
    ("MIME type lookup", mime_lookup),
    ("ZIP integrity tester", zip_test),
    ("Line-ending detector", line_endings),
    ("CSV delimiter detector", csv_delimiter),
    ("Markdown heading extractor", markdown_headings),
    ("Text privacy redactor", redact_text),
    ("URL scheme checker", url_scheme_check),
    ("HTTP status explainer", http_status_info),
    ("Common text finder", common_text),
    ("File extension report", file_extension_report),
]

print("\033[1;32m")
print("=" * 48)
print("       CHETAN CYBER TOOLBOX")
print("          BATCH 081 - 100")
print("=" * 48)
print("\033[0m")

for i, (name, _) in enumerate(TOOLS, 81):
    print(f"{i}. {name}")

try:
    choice = int(input("\nSelect tool number: "))
    if 81 <= choice <= 100:
        TOOLS[choice - 81][1]()
    else:
        print("Choose 81 to 100.")
except ValueError:
    print("Enter a valid number.")
