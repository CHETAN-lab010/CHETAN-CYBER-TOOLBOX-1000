import hashlib
import json
import os
import platform
import re
import shutil
import string
from pathlib import Path
from datetime import datetime

def lesson():
    lessons = {
        1: "Hashing creates a fixed-length digest of data.",
        2: "Base64 is encoding, not encryption.",
        3: "HTTPS protects data during transmission.",
        4: "Two-factor authentication adds account protection.",
        5: "Backups help recover important information.",
        6: "Updates fix known software vulnerabilities.",
        7: "Never share passwords or OTPs.",
        8: "Phishing messages imitate trusted sources.",
        9: "File hashes can help detect file changes.",
        10: "Use unique passwords for different accounts."
    }
    for n, text in lessons.items():
        print(f"{n}. {text}")

def quiz():
    questions = [
        ("What does HTTPS protect?", ["Data in transit", "Keyboard", "Screen"], 1),
        ("Is Base64 encryption?", ["Yes", "No"], 2),
        ("What is 2FA?", ["Two-factor authentication", "File format"], 1),
        ("What is phishing?", ["Online fraud", "Backup"], 1),
        ("Why update software?", ["Fix issues", "Slow phone"], 1)
    ]
    score = 0
    for question, options, answer in questions:
        print("\n" + question)
        for i, option in enumerate(options, 1):
            print(f"{i}. {option}")
        choice = input("Answer: ")
        if choice.isdigit() and int(choice) == answer:
            print("Correct!")
            score += 1
        else:
            print("Incorrect.")
    print(f"\nScore: {score}/{len(questions)}")

def security_checklist():
    items = [
        "Use unique passwords",
        "Enable two-factor authentication",
        "Keep software updated",
        "Review account recovery options",
        "Keep backups",
        "Avoid unknown downloads",
        "Check website addresses",
        "Protect personal information"
    ]
    for item in items:
        print("[ ]", item)

def text_checksum():
    text = input("Text: ").encode()
    import zlib
    print("CRC32:", format(zlib.crc32(text), "08x"))

def file_exists():
    path = Path(input("File path: ").strip())
    print("Exists" if path.is_file() else "Not found")

def file_extension():
    path = Path(input("Filename: "))
    print("Extension:", path.suffix or "None")

def directory_size():
    root = Path(input("Directory: ").strip())
    if not root.is_dir():
        print("Directory not found")
        return
    total = sum(f.stat().st_size for f in root.rglob("*") if f.is_file())
    print("Total bytes:", total)

def system_info():
    print("OS:", platform.system())
    print("Version:", platform.version())
    print("Machine:", platform.machine())
    print("Python:", platform.python_version())

def disk_info():
    total, used, free = shutil.disk_usage(".")
    print("Total GB:", round(total / 1024**3, 2))
    print("Used GB:", round(used / 1024**3, 2))
    print("Free GB:", round(free / 1024**3, 2))

def environment_info():
    print("Python executable:", os.sys.executable)
    print("Working directory:", os.getcwd())
    print("Python version:", platform.python_version())

def json_pretty():
    try:
        data = json.loads(input("JSON: "))
        print(json.dumps(data, indent=4))
    except json.JSONDecodeError as e:
        print("Invalid JSON:", e)

def json_validate():
    try:
        json.loads(input("JSON: "))
        print("Valid JSON")
    except json.JSONDecodeError:
        print("Invalid JSON")

def text_to_ascii():
    text = input("Text: ")
    print([ord(c) for c in text])

def ascii_to_text():
    try:
        nums = [int(x) for x in input("ASCII numbers separated by spaces: ").split()]
        if any(n < 0 or n > 127 for n in nums):
            print("ASCII values must be 0-127")
            return
        print("".join(chr(n) for n in nums))
    except ValueError:
        print("Invalid numbers")

def binary_length():
    text = input("Text: ").encode()
    print("Binary:", " ".join(format(x, "08b") for x in text))
    print("Bits:", len(text) * 8)

def hex_length():
    text = input("Text: ").encode()
    print("Hex:", text.hex())
    print("Hex characters:", len(text.hex()))

def timestamp():
    now = datetime.now().astimezone()
    print("Local time:", now.isoformat())
    print("Unix timestamp:", int(now.timestamp()))

def extension_count():
    folder = Path(input("Directory: ").strip())
    if not folder.is_dir():
        print("Directory not found")
        return
    counts = {}
    for f in folder.iterdir():
        if f.is_file():
            ext = f.suffix.lower() or "[no extension]"
            counts[ext] = counts.get(ext, 0) + 1
    print(json.dumps(counts, indent=4))

def duplicate_line_finder():
    lines = input("Enter multiple lines: ").splitlines()
    seen = set()
    duplicates = set()
    for line in lines:
        if line in seen:
            duplicates.add(line)
        seen.add(line)
    print("Duplicate lines:", sorted(duplicates))

def filename_check():
    name = input("Filename: ")
    invalid = '<>:"/\\|?*'
    print("Invalid characters:", [c for c in name if c in invalid])
    print("Basic filename check complete")

TOOLS = [
    ("Cyber Security Lessons", lesson),
    ("Security Awareness Quiz", quiz),
    ("Security Checklist", security_checklist),
    ("CRC32 Checksum", text_checksum),
    ("File Existence Checker", file_exists),
    ("File Extension Viewer", file_extension),
    ("Directory Size Calculator", directory_size),
    ("System Information", system_info),
    ("Disk Information", disk_info),
    ("Environment Information", environment_info),
    ("JSON Pretty Printer", json_pretty),
    ("JSON Validator", json_validate),
    ("Text to ASCII", text_to_ascii),
    ("ASCII to Text", ascii_to_text),
    ("Binary Converter", binary_length),
    ("Hex Converter", hex_length),
    ("Timestamp Viewer", timestamp),
    ("File Extension Counter", extension_count),
    ("Duplicate Line Finder", duplicate_line_finder),
    ("Filename Checker", filename_check)
]

def main():
    print("\nCHETAN CYBER TOOLBOX | TOOLS 061-080")
    for i, (name, _) in enumerate(TOOLS, 61):
        print(f"{i:03} | {name}")

    while True:
        choice = input("\nTool number (0 Exit): ").strip()
        if choice == "0":
            break
        if not choice.isdigit() or not 61 <= int(choice) <= 80:
            print("Invalid choice")
            continue
        name, function = TOOLS[int(choice) - 61]
        print("\n[TOOL]", name)
        try:
            function()
        except (ValueError, OSError, TypeError) as e:
            print("Error:", e)

if __name__ == "__main__":
    main()
