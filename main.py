import os

TEXT = 'Grandma, imagine a village fair where people bring their clever robot helpers to show off what they have built — the whole town watches the judging, and the best builders take home real prize money. That is make.fun.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(TEXT + "\n")