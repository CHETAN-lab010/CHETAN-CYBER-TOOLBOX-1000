import os
import sys
import json
import hashlib
import base64
import urllib.parse
import platform
import getpass
import string

G = "\033[92m"
C = "\033[96m"
R = "\033[91m"
Y = "\033[93m"
W = "\033[0m"

def banner():
    os.system("clear")
    print(G + r"""
   ██████╗██╗  ██╗███████╗████████╗ █████╗ ███╗   ██╗
  ██╔════╝██║  ██║██╔════╝╚══██╔══╝██╔══██╗████╗  ██║
  ██║     ███████║█████╗     ██║   ███████║██╔██╗ ██║
  ██║     ██╔══██║██╔══╝     ██║   ██╔══██║██║╚██╗██║
  ╚██████╗██║  ██║███████╗   ██║   ██║  ██║██║ ╚████║
   ╚═════╝╚═╝  ╚═╝╚══════╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═══╝
          CYBER TOOLBOX 1000 | V1
""" + W)
    print(C + "  EDUCATIONAL • DEFENSIVE • LOCAL TOOLS" + W)
    print(G + "  =====================================" + W)

def text_analyzer():
    data = input("Enter text: ")
    print("Characters:", len(data))
    print("Words:", len(data.split()))
    print("Lines:", len(data.splitlines()) or 1)

def case_converter():
    data = input("Enter text: ")
    print("1. UPPERCASE  2. lowercase  3. Title Case")
    choice = input("Select: ")
    if choice == "1":
        print(data.upper())
    elif choice == "2":
        print(data.lower())
    elif choice == "3":
        print(data.title())
    else:
        print("Invalid choice")

def base64_tool():
    print("1. Encode  2. Decode")
    choice = input("Select: ")
    data = input("Enter text: ")
    try:
        if choice == "1":
            print(base64.b64encode(data.encode()).decode())
        elif choice == "2":
            print(base64.b64decode(data, validate=True).decode())
        else:
            print("Invalid choice")
    except Exception:
        print("Invalid Base64 or text input")

def url_tool():
    print("1. URL Encode  2. URL Decode")
    choice = input("Select: ")
    data = input("Enter text: ")
    if choice == "1":
        print(urllib.parse.quote(data, safe=""))
    elif choice == "2":
        print(urllib.parse.unquote(data))
    else:
        print("Invalid choice")

def sha256_tool():
    data = input("Enter test text: ")
    print("SHA256:", hashlib.sha256(data.encode()).hexdigest())

def file_hash_tool():
    path = input("File path: ").strip()
    if not os.path.isfile(path):
        print("File not found")
        return
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    print("File SHA256:", h.hexdigest())

def json_formatter():
    data = input("Paste JSON: ")
    try:
        parsed = json.loads(data)
        print(json.dumps(parsed, indent=4, ensure_ascii=False))
    except json.JSONDecodeError as e:
        print("Invalid JSON:", e)

def password_audit():
    print(Y + "Use a sample password, never enter your real password." + W)
    password = getpass.getpass("Sample password: ")
    checks = [
        ("At least 12 characters", len(password) >= 12),
        ("Uppercase letter", any(c.isupper() for c in password)),
        ("Lowercase letter", any(c.islower() for c in password)),
        ("Number", any(c.isdigit() for c in password)),
        ("Special character", any(c in string.punctuation for c in password))
    ]
    for name, passed in checks:
        print(("PASS " if passed else "FAIL ") + name)
    print("Checks passed:", sum(x[1] for x in checks), "/ 5")
    del password

def system_info():
    print("Operating system:", platform.system())
    print("Release:", platform.release())
    print("Machine:", platform.machine())
    print("Python:", platform.python_version())

TOOLS = [
    ("Text Analyzer", text_analyzer),
    ("Text Case Converter", case_converter),
    ("Base64 Encoder / Decoder", base64_tool),
    ("URL Encoder / Decoder", url_tool),
    ("SHA256 Text Hash", sha256_tool),
    ("File SHA256 Checker", file_hash_tool),
    ("JSON Formatter", json_formatter),
    ("Password Security Checklist", password_audit),
    ("System Information", system_info)
]

def main():
    while True:
        banner()
        print(C + "\n  AVAILABLE TOOLS" + W)
        for i, (name, _) in enumerate(TOOLS, 1):
            print(f"  [{i:02}] {name}")
        print("  [00] Exit")
        choice = input(G + "\n  CHETAN@CYBER >> " + W).strip()

        if choice == "0":
            print("Closing Cyber Toolbox...")
            break
        if choice.isdigit() and 1 <= int(choice) <= len(TOOLS):
            banner()
            name, function = TOOLS[int(choice) - 1]
            print(Y + "\n  TOOL: " + name + W + "\n")
            try:
                function()
            except (KeyboardInterrupt, EOFError):
                print("\nOperation cancelled.")
            input("\nPress Enter to return to menu...")
        else:
            print(R + "Invalid option" + W)
            input("Press Enter...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExited.")
