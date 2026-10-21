import json

# Let's inspect index.html and update it cleanly.
with open('/Users/a001/.gemini/antigravity/scratch/shipping-optimizer/initial_data.json', 'r', encoding='utf-8') as f:
    initial_db = json.load(f)

print(f"Database ready: {len(initial_db['countries'])} countries, {len(initial_db['routes'])} routes")
