import pathlib, re

# i18n keys
p = pathlib.Path('src/messages/en.json'); t = p.read_text(encoding='utf-8')
t = t.replace('"requiredField": "Required field"', '"requiredField": "Required field",\n    "showPassword": "Show password",\n    "hidePassword": "Hide password"')
p.write_text(t, encoding='utf-8')
p = pathlib.Path('src/messages/si.json'); t = p.read_text(encoding='utf-8')
# locate si requiredField value generically
m = re.search(r'"requiredField": "[^"]*"', t)
assert m, 'si requiredField not found'
t = t.replace(m.group(0), m.group(0) + ',\n    "showPassword": "මුරපදය පෙන්වන්න",\n    "hidePassword": "මුරපදය සඟවන්න"')
p.write_text(t, encoding='utf-8')

files = [
    'src/components/auth/login-form.tsx',
    'src/components/auth/register-form.tsx',
    'src/components/auth/supplier-register-form.tsx',
    'src/components/auth/reset-password-form.tsx',
]
for f in files:
    p = pathlib.Path(f); t = p.read_text(encoding='utf-8')
    # swap password <input ... type="password" ... /> blocks for PasswordInput
    def swap(match):
        block = match.group(0)
        block = block.replace('<input', '<PasswordInput', 1)
        block = re.sub(r'\s*type="password"', '', block, count=1)
        return block
    t2 = re.sub(r'<input\b(?:(?!\/?>)[\s\S])*?type="password"(?:(?!\/?>)[\s\S])*?/>', swap, t)
    assert t2 != t or 'type="password"' not in t, f
    t = t2
    # add import after the FormField import line if present, else after first import
    if 'password-input' not in t:
        lines = t.split('\n')
        idx = next((i for i, l in enumerate(lines) if l.startswith('import')), 0)
        lines.insert(idx, 'import { PasswordInput } from "@/components/auth/password-input";')
        t = '\n'.join(lines)
    p.write_text(t, encoding='utf-8')
print('password inputs swapped')
