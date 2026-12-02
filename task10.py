import re

with open("mailbox.txt", encoding="utf-8", errors="ignore") as f:
    lines = f.readlines()

matched = [line.strip() for line in lines if re.search(r"\bgradebook\b", line, re.IGNORECASE)]
result = "\n".join(matched)

with open("output.txt", "w", encoding="utf-8") as out:
    out.write(result + ("\n" if result else ""))

print(result)
