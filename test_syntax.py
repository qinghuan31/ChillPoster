import ast

with open('app/routers/media_organize.py', 'r', encoding='utf-8') as f:
    source = f.read()

try:
    ast.parse(source)
    print("OK")
except SyntaxError as e:
    print(f"Syntax error at line {e.lineno}: {e.msg}")
    print(e.text)
