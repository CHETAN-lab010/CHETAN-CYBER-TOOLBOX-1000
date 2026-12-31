import hashlib
import hmac
import os
import json
import re
import secrets
import string
from pathlib import Path

def hash_text(algo):
    text = input("Enter text: ")
    print(hashlib.new(algo, text.encode()).hexdigest())

def file_info():
    p = Path(input("File path: ").strip())
    if p.is_file():
        print("Name:", p.name)
        print("Size:", p.stat().st_size, "bytes")
    else:
        print("File not found")

def file_sha256():
    p = Path(input("File path: ").strip())
    if not p.is_file():
        print("File not found")
        return
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    print("SHA256:", h.hexdigest())

def random_password():
    chars = string.ascii_letters + string.digits + string.punctuation
    print("Generated password:", ''.join(secrets.choice(chars) for _ in range(20)))

def password_check():
    p = input("Enter a sample password: ")
    checks = [
        len(p) >= 12,
        any(c.isupper() for c in p),
        any(c.islower() for c in p),
        any(c.isdigit() for c in p),
        any(c in string.punctuation for c in p)
    ]
    print("Passed checks:", sum(checks), "/ 5")

def json_check():
    try:
        obj = json.loads(input("JSON: "))
        print(json.dumps(obj, indent=4))
        print("Valid JSON")
    except json.JSONDecodeError as e:
        print("Invalid JSON:", e)

def regex_check():
    pattern = input("Pattern: ")
    text = input("Text: ")
    try:
        print("Match:", bool(re.search(pattern, text)))
    except re.error as e:
        print("Regex error:", e)

def hmac_check():
    key = input("Test key: ").encode()
    message = input("Message: ").encode()
    result = hmac.new(key, message, hashlib.sha256).hexdigest()
    print("HMAC-SHA256:", result)

def text_file_count():
    p = Path(input("Text file path: ").strip())
    if not p.is_file():
        print("File not found")
        return
    data = p.read_text(errors="replace")
    print("Characters:", len(data))
    print("Words:", len(data.split()))
    print("Lines:", len(data.splitlines()))

def safe_filename():
    name = input("Filename: ")
    cleaned = re.sub(r'[^A-Za-z0-9._-]', '_', name)
    print("Safe filename:", cleaned)

def hex_encode():
    print(input("Text: ").encode().hex())

def hex_decode():
    try:
        print(bytes.fromhex(input("Hex: ")).decode())
    except (ValueError, UnicodeDecodeError):
        print("Invalid hex or text")

def binary_encode():
    print(' '.join(format(b, '08b') for b in input("Text: ").encode()))

def binary_decode():
    try:
        bits = input("Binary bytes: ").split()
        print(bytes(int(b, 2) for b in bits).decode())
    except (ValueError, UnicodeDecodeError):
        print("Invalid binary data")

def text_checksum():
    data = input("Text: ").encode()
    print("CRC32:", format(__import__('zlib').crc32(data), '08x'))

def url_parts():
    u = input("URL: ")
    from urllib.parse import urlsplit
    print(urlsplit(u))

def json_keys():
    try:
        obj = json.loads(input("JSON object: "))
        if isinstance(obj, dict):
            print("Keys:", list(obj.keys()))
        else:
            print("JSON is not an object")
    except json.JSONDecodeError:
        print("Invalid JSON")

def duplicate_words():
    words = input("Text: ").lower().split()
    seen = set()
    duplicates = set()
    for word in words:
        if word in seen:
            duplicates.add(word)
        seen.add(word)
    print("Duplicate words:", sorted(duplicates))

def file_extension():
    p = Path(input("Filename: "))
    print("Extension:", p.suffix or "No extension")

def hmac_verify():
    key = input("Test key: ").encode()
    msg = input("Message: ").encode()
    expected = input("Expected HMAC-SHA256: ").strip().lower()
    actual = hmac.new(key, msg, hashlib.sha256).hexdigest()
    print("MATCH" if hmac.compare_digest(actual, expected) else "MISMATCH")

TOOLS = [
    ("SHA1 Digest", lambda: hash_text("sha1")),
    ("SHA3-256 Digest", lambda: hash_text("sha3_256")),
    ("SHA512 Digest", lambda: hash_text("sha512")),
    ("File Information", file_info),
    ("File SHA256", file_sha256),
    ("Secure Password Generator", random_password),
    ("Password Checklist", password_check),
    ("JSON Validator", json_check),
    ("Regex Tester", regex_check),
    ("HMAC-SHA256 Generator", hmac_check),
    ("Text File Statistics", text_file_count),
    ("Safe Filename Creator", safe_filename),
    ("Hex Encoder", hex_encode),
    ("Hex Decoder", hex_decode),
    ("Binary Encoder", binary_encode),
    ("Binary Decoder", binary_decode),
    ("CRC32 Checksum", text_checksum),
    ("URL Parts Viewer", url_parts),
    ("JSON Key Viewer", json_keys),
    ("Duplicate Word Finder", duplicate_words)
]

def main():
    print("\nCHETAN CYBER TOOLBOX | TOOLS 021-040")
    for i, (name, _) in enumerate(TOOLS, 21):
        print(f"{i:03} | {name}")

    while True:
        choice = input("\nTool number (0 Exit): ").strip()
        if choice == "0":
            break
        if not choice.isdigit() or not 21 <= int(choice) <= 40:
            print("Invalid choice")
            continue
        name, function = TOOLS[int(choice) - 21]
        print("\n", name)
        try:
            function()
        except (ValueError, OSError, TypeError) as e:
            print("Error:", e)

if __name__ == "__main__":
    main()
