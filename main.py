# make.fun entry
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write('Butter sourdough outside, layer grated cheddar and gruyère with Dijon inside, cook low 4 minutes a side under a lid, rest 1 minute so the cheese sets into strings, not soup.')
