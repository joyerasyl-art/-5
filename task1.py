import re

with open("mailbox.txt", encoding="utf-8", errors="ignore") as f:
    text = f.read()

accounts = sorted(set(re.findall(r"^From:\s*.*?([\w.-]+)@[\w.-]+", text, re.MULTILINE)))
result = "\n".join(accounts)

with open("output.txt", "w", encoding="utf-8") as out:
    out.write(result + ("\n" if result else ""))

print(result)
