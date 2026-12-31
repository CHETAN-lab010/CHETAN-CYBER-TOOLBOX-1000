import re
import json
import csv
import math
import string
import secrets
import hashlib
from pathlib import Path
from collections import Counter

def word_length_report():
    text = input("Enter text: ")
    words = text.split()
    print("Words:", len(words))
    print("Average word length:",
          round(sum(map(len, words))/len(words), 2) if words else 0)

def sentence_counter():
    text = input("Enter text: ")
    print("Sentences:", len(re.findall(r'[.!?]+', text)))

def whitespace_report():
    text = input("Enter text: ")
    print("Spaces:", text.count(" "))
    print("Tabs:", text.count("\t"))
    print("Newlines:", text.count("\n"))

def remove_blank_lines():
    p = Path(input("File path: "))
    try:
        lines = p.read_text().splitlines()
        result = [x for x in lines if x.strip()]
        print("\n".join(result))
    except Exception as e:
        print("Error:", e)

def sort_lines():
    lines = input("Enter lines separated by |: ").split("|")
    print("\n".join(sorted(lines, key=str.lower)))

def unique_lines():
    lines = input("Enter lines separated by |: ").split("|")
    print("\n".join(dict.fromkeys(lines)))

def character_frequency():
    text = input("Text: ")
    for char, count in Counter(text).most_common():
        print(repr(char), count)

def word_frequency_report():
    words = re.findall(r"\b\w+\b", input("Text: ").lower())
    for word, count in Counter(words).most_common(15):
        print(word, count)

def binary_length():
    try:
        n = int(input("Enter number: "))
        print("Binary:", bin(n))
        print("Binary digits:", len(bin(abs(n))) - 2)
    except ValueError:
        print("Invalid number")

def number_base_converter():
    try:
        n = int(input("Decimal number: "))
        print("Binary:", bin(n))
        print("Octal:", oct(n))
        print("Hexadecimal:", hex(n))
    except ValueError:
        print("Invalid number")

def json_type_report():
    try:
        data = json.loads(input("JSON text: "))
        print("Root type:", type(data).__name__)
        if isinstance(data, dict):
            for k, v in data.items():
                print(k, ":", type(v).__name__)
        elif isinstance(data, list):
            print("Items:", len(data))
    except Exception as e:
        print("JSON error:", e)

def csv_row_count():
    p = input("CSV file: ")
    try:
        with open(p, newline="", encoding="utf-8-sig") as f:
            print("Rows:", sum(1 for _ in csv.reader(f)))
    except Exception as e:
        print("Error:", e)

def file_name_cleaner():
    name = input("Filename: ")
    clean = re.sub(r'[^\w.-]', "_", name)
    print("Safe filename suggestion:", clean)

def sha224_text():
    text = input("Text: ")
    print(hashlib.sha224(text.encode()).hexdigest())

def sha3_512_text():
    text = input("Text: ")
    print(hashlib.sha3_512(text.encode()).hexdigest())

def random_identifier():
    print("Random ID:", secrets.token_hex(16))

def password_strength_check():
    p = input("Sample password only (not your real password): ")
    checks = {
        "At least 12 characters": len(p) >= 12,
        "Uppercase letter": bool(re.search(r"[A-Z]", p)),
        "Lowercase letter": bool(re.search(r"[a-z]", p)),
        "Digit": bool(re.search(r"\d", p)),
        "Symbol": bool(re.search(r"[^A-Za-z0-9]", p))
    }
    for label, ok in checks.items():
        print(("OK " if ok else "NO ") + label)
    print("This is a basic checklist, not a security guarantee.")

def percentage_calculator():
    try:
        a = float(input("Value: "))
        b = float(input("Total: "))
        print("Percentage:", round(a / b * 100, 2) if b else "Cannot divide by zero")
    except ValueError:
        print("Invalid number")

def average_calculator():
    try:
        nums = [float(x) for x in input("Numbers separated by commas: ").split(",")]
        print("Average:", sum(nums) / len(nums))
    except Exception:
        print("Invalid input")

def text_checksum():
    text = input("Text: ").encode()
    print("SHA256 checksum:", hashlib.sha256(text).hexdigest())

def character_set_report():
    text = input("Text: ")
    print("ASCII only:", text.isascii())
    print("Contains letters:", any(c.isalpha() for c in text))
    print("Contains digits:", any(c.isdigit() for c in text))
    print("Contains symbols:", any(not c.isalnum() and not c.isspace() for c in text))

TOOLS = [
    ("Word length report", word_length_report),
    ("Sentence counter", sentence_counter),
    ("Whitespace report", whitespace_report),
    ("Blank line remover", remove_blank_lines),
    ("Line sorter", sort_lines),
    ("Unique line extractor", unique_lines),
    ("Character frequency", character_frequency),
    ("Word frequency report", word_frequency_report),
    ("Binary length calculator", binary_length),
    ("Number base converter", number_base_converter),
    ("JSON type report", json_type_report),
    ("CSV row counter", csv_row_count),
    ("Filename cleaner", file_name_cleaner),
    ("SHA224 text hash", sha224_text),
    ("SHA3-512 text hash", sha3_512_text),
    ("Random identifier", random_identifier),
    ("Password checklist", password_strength_check),
    ("Percentage calculator", percentage_calculator),
    ("Average calculator", average_calculator),
    ("Text checksum", text_checksum),
    ("Character set report", character_set_report),
]

print("\033[1;32mCHETAN CYBER TOOLBOX - 101 TO 120\033[0m")
for i, (name, _) in enumerate(TOOLS, 101):
    print(f"{i}. {name}")

try:
    n = int(input("\nSelect tool: "))
    if 101 <= n <= 120:
        TOOLS[n - 101][1]()
    else:
        print("Choose 101 to 120.")
except ValueError:
    print("Invalid choice.")
