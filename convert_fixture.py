import sys

with open('data.json', 'rb') as f:
    content = f.read()

# Remove UTF-16 BOM if present and decode
if content.startswith(b'\xff\xfe'):
    text = content.decode('utf-16')
elif content.startswith(b'\xfe\xff'):
    text = content.decode('utf-16-be')
else:
    text = content.decode('utf-8', errors='ignore')

with open('data.json', 'w', encoding='utf-8') as f:
    f.write(text)

print("Converted data.json to UTF-8")
