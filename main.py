"""Write a plain-language explanation of make.fun to /output/entry.txt."""

import os

NOTE = 'Grandma, imagine a village fair where people bring their clever robot helpers to show off what they have built — the whole town watches the judging, and the best builders take home real prize money. That is make.fun.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()