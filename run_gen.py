import re

with open('/Users/a001/.gemini/antigravity/scratch/shipping-optimizer/test_parse_wb.py', 'r', encoding='utf-8') as f:
    t = f.read()

m = re.search(r'raw_text = """(.*?)"""', t, re.DOTALL)
sample_wanb_text = m.group(1) if m else ""

with open('/Users/a001/.gemini/antigravity/scratch/shipping-optimizer/generate_app_file.py', 'r', encoding='utf-8') as f:
    script = f.read()

# insert sample_wanb_text definition before html_content
insertion = f"\nsample_wanb_text = {repr(sample_wanb_text)}\n"
script = script.replace("html_content = '''<!DOCTYPE html>", insertion + "\nhtml_content = '''<!DOCTYPE html>")

with open('/Users/a001/.gemini/antigravity/scratch/shipping-optimizer/generate_app_file.py', 'w', encoding='utf-8') as f:
    f.write(script)

print("generate_app_file.py patched.")
