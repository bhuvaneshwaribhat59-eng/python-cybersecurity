import re

text = "bhuvanasjec.ac"
pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
emails = re.findall(pattern, text)
print("Extracted Email IDs:")
for  email in emails:
    print(email)