import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BATCH_DIR = ROOT / "tools" / "batch1"

BATCHES = [
    ("001-020", "Basic text and encoding tools", "tools_001_020.py"),
    ("021-040", "Hashing and file utilities", "tools_021_040.py"),
    ("041-060", "Password and system utilities", "tools_041_060.py"),
    ("061-080", "Cyber education and system tools", "tools_061_080.py"),
    ("081-100", "Extra security and file utilities", "tools_081_100.py"),
    ("101-120", "Text and data utilities", "tools_101_120.py"),
]

def main():
    while True:
        print("\n\033[1;32m")
        print("=" * 48)
        print("       CHETAN CYBER TOOLBOX")
        print("          MASTER DASHBOARD")
        print("=" * 48)
        print("\033[0m")

        for i, (numbers, name, filename) in enumerate(BATCHES, 1):
            status = "READY" if (BATCH_DIR / filename).is_file() else "MISSING"
            print(f"{i}. Tools {numbers} | {name} [{status}]")

        print("0. Exit")

        choice = input("\nSelect batch: ").strip()

        if choice == "0":
            print("Exiting toolbox.")
            break

        if not choice.isdigit() or not 1 <= int(choice) <= len(BATCHES):
            print("Invalid choice.")
            continue

        numbers, name, filename = BATCHES[int(choice) - 1]
        script = BATCH_DIR / filename

        if not script.is_file():
            print("Batch file missing:", filename)
            continue

        print(f"\nOpening tools {numbers}...")
        subprocess.run([sys.executable, str(script)], cwd=ROOT)

if __name__ == "__main__":
    main()
