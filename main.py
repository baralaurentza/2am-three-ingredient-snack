import os

# The 2 A.M. Three-Ingredient Snack.
#
# Design notes, from the chef-assistant skill:
# - Constraint first: exactly three ingredients, one pan,
#   no chopping, because nobody cooks properly at 2 a.m.
# - The tortilla is both plate and crust: it crisps in
#   the dry pan while the egg sets on top of it.
# - Spread the egg thin, almost to the edges, so every
#   bite gets egg, cheese, and crisp tortilla together.
# - Cover briefly to melt the cheese, then uncover so
#   the underside spots gold instead of steaming soft.
# - Fold and rest twenty seconds: the cheese glues the
#   fold, the centre stays soft, the edges stay crisp.
# - Washing-up is one fork and the pan you ate from,
#   which is the real recipe requirement at this hour.

TEXT = """Three ingredients: 1 flour tortilla, 1 egg, 40 g grated cheddar (or any melting cheese).
1. Put the tortilla in a dry nonstick pan over medium heat.
2. Crack the egg into the centre; break the yolk and spread it thin with a fork, almost to the edges.
3. Scatter cheese over the egg. Cover 90 seconds, until the white is just set and the cheese melts.
4. Uncover 30 seconds more so the underside turns crisp and spotted gold.
5. Fold in half, rest 20 seconds, eat straight from the pan.
Why it works at 2 a.m.: one pan, no chopping, crisp edges against a soft salty centre - and the washing-up is a fork."""


# Revision: crisp edges, soft centre, one fork to wash.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


main()
