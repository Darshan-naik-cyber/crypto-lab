import os
import sys

BASE = "challenges"

BANNER = r"""
=========================================
   WELCOME TO THE CRYPTO CTF LAB
=========================================
  Crack ciphers. Break weak crypto.
  Learn by solving real challenges.
=========================================
"""

while True:
    print(BANNER)

    folders = sorted(os.listdir(BASE))

    for idx, folder in enumerate(folders, 1):
        print(f"[{idx}] {folder}")

    print("[0] Exit")

    choice = input("\nSelect challenge number: ")

    if choice == "0":
        print("\nThanks for playing Crypto CTF Lab. Goodbye!\n")
        break

    try:
        selected = folders[int(choice) - 1]
        os.system(f"{sys.executable} {BASE}/{selected}/challenge.py")

        input("\nPress Enter to return to menu...")
        os.system("clear" if os.name != "nt" else "cls")

    except (ValueError, IndexError):
        print("\nInvalid choice. Try again.\n")
