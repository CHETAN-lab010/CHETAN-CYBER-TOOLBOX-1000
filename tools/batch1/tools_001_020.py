import re
import base64
import hashlib
import json
import urllib.parse
import string
import secrets
import uuid
import html
import os
import platform
import ipaddress
import socket
from datetime import datetime

TOOLS = {
1: ("Word Counter", lambda: print("Words:", len(input("Text: ").split()))),
2: ("Character Counter", lambda: print("Characters:", len(input("Text: ")))),
3: ("Uppercase Converter", lambda: print(input("Text: ").upper())),
4: ("Lowercase Converter", lambda: print(input("Text: ").lower())),
5: ("Title Converter", lambda: print(input("Text: ").title())),
6: ("Reverse Text", lambda: print(input("Text: ")[::-1])),
7: ("Remove Spaces", lambda: print(" ".join(input("Text: ").split()))),
8: ("Line Counter", lambda: print("Lines:", len(input("Text: ").splitlines()))),
9: ("Vowel Counter", lambda: print("Vowels:", sum(c.lower() in "aeiou" for c in input("Text: ")))),
10: ("Digit Counter", lambda: print("Digits:", sum(c.isdigit() for c in input("Text: ")))),
11: ("Base64 Encode", lambda: print(base64.b64encode(input("Text: ").encode()).decode())),
12: ("Base64 Decode", lambda: print(base64.b64decode(input("Base64: "), validate=True).decode())),
13: ("URL Encode", lambda: print(urllib.parse.quote(input("Text: "), safe=""))),
14: ("URL Decode", lambda: print(urllib.parse.unquote(input("URL text: ")))),
15: ("HTML Escape", lambda: print(html.escape(input("HTML text: ")))),
16: ("HTML Unescape", lambda: print(html.unescape(input("Encoded HTML: ")))),
17: ("SHA256 Generator", lambda: print(hashlib.sha256(input("Text: ").encode()).hexdigest())),
18: ("SHA512 Generator", lambda: print(hashlib.sha512(input("Text: ").encode()).hexdigest())),
19: ("MD5 Generator", lambda: print(hashlib.md5(input("Text: ").encode()).hexdigest())),
20: ("UUID Generator", lambda: print(uuid.uuid4()))
}

def main():
    print("\n=== CHETAN CYBER TOOLBOX ===")
    print("=== BATCH 1 : TOOLS 001-020 ===")

    for number, (name, _) in TOOLS.items():
        print(f"{number:03} | {name}")

    while True:
        choice = input("\nTool number (0 Exit): ").strip()

        if choice == "0":
            break

        if not choice.isdigit() or int(choice) not in TOOLS:
            print("Invalid tool number")
            continue

        number = int(choice)
        name, function = TOOLS[number]

        print(f"\n[TOOL {number:03}] {name}")
        try:
            function()
        except (ValueError, UnicodeDecodeError, TypeError) as error:
            print("Input error:", error)
        except KeyboardInterrupt:
            print("\nCancelled")

if __name__ == "__main__":
    main()
