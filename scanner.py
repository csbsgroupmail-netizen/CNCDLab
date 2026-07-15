import re  

key = ["auto","break","case","char","const","continue","default",
       "do","double","else","enum","extern","float","for","goto",
       "if","int","long","register","return","short","signed","sizeof",
       "static","struct","switch","typedef","union","unsigned","void",
       "volatile","while"]

op = ['==', '!=', '<=', '>=', '+', '-', '*', '/', '%', '=', '!', '>', '<']

sp = [',', ';', '&', ':', '\n', '{', '}', '(', ')', '#', '<', '>', '"', '\\']

with open(r'D:\CNCD3242\sum.c', 'r') as f:
    file_content = f.read()

res = re.findall(r'"[^"\\]*(?:\\.[^"\\]*)*"|<[a-zA-Z_]\w*\.h>|[a-zA-Z_]\w*|==|!=|<=|>=|[-+*/%=!><]|[.,;&:{}\(\)\n#]', file_content)

for i in res:
    if i in key:
        print(f"Keywords : {i}")
print()

for i in res:
    if i in op:
        print(f"Operators : {i}")
print()

for i in res:
    if i in sp:
        display_char = repr(i) if i == '\n' else i
        print(f"Special Characters : {display_char}")
print()

for i in res:
    if i.startswith('"') or i.startswith('<'):
        continue
        
    if i in ['include', 'define']:
        continue

    if i not in key and i not in op and i not in sp and not i.isnumeric():
        print(f"Variables : {i}")
print()
