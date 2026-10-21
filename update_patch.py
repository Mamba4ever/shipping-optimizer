# Let's inspect and rewrite index.html with editing/overwriting capabilities
with open("/Users/a001/.gemini/antigravity/scratch/shipping-optimizer/index.html", "r", encoding="utf-8") as f:
    content = f.read()

print("File size:", len(content))
