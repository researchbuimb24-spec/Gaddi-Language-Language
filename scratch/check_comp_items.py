import json

with open('scratch/consolidated_comp_lex.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

for item in items:
    if 420 <= item.get('sl_no', 0) <= 435:
        print(item)
