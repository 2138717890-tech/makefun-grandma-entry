"""Write a plain-language explanation of make.fun to /output/entry.txt."""

from pathlib import Path

NOTE = 'Grandma, imagine a village fair where people bring their clever robot helpers to show off what they have built — the whole town watches the judging, and the best builders take home real prize money. That is make.fun.'


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "entry.txt").open("w", encoding="utf-8", newline="\n") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()