import os
# Revision: crisp edges, soft centre.
TEXT = 'Three ingredients: 1 flour tortilla, 1 egg, 40 g grated cheddar (or any melting cheese).\n1. Put the tortilla in a dry nonstick pan over medium heat.\n2. Crack the egg into the centre; break the yolk and spread it thin with a fork, almost to the edges.\n3. Scatter cheese over the egg. Cover 90 seconds, until the white is just set and the cheese melts.\n4. Uncover 30 seconds more so the underside turns crisp and spotted gold.\n5. Fold in half, rest 20 seconds, eat straight from the pan.\nWhy it works at 2 a.m.: one pan, no chopping, crisp edges against a soft salty centre - and the washing-up is a fork.'
try:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
except OSError:
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
