with open("app.py", "r", encoding="latin-1") as f:
    content = f.read()

with open("app.py", "w", encoding="utf-8") as f:
    f.write(content)