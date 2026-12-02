import re

with open("mailbox.txt", encoding="utf-8", errors="ignore") as f:
    text = f.read()

values = sorted(
    set(re.findall(r"^X-DSPAM-Confidence:\s*([0-9]*\.?[0-9]+)", text, re.MULTILINE)),
    key=float,
)
result = "\n".join(values)

with open("output.txt", "w", encoding="utf-8") as out:
    out.write(result + ("\n" if result else ""))

print(result)
