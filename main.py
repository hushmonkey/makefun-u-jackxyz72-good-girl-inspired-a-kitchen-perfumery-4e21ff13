from pathlib import Path

RECIPE = """Good Girl-inspired kitchen perfume, about a 100 g batch.
Base: 70 g vodka or perfumers' alcohol.
Notes (Good Girl only: almond, coffee, tuberose, jasmine sambac, tonka bean, cacao, vanilla): coffee 7 g, tonka bean 6 g, vanilla 5 g, almond 5 g, cacao 4 g, tuberose 2 g, jasmine sambac 1 g.
Character: bright tuberose-jasmine heart, coffee-cacao middle, sweet almond-tonka-vanilla base.
Mix: pour the oils into a clean glass bottle, add the alcohol, cap tightly, and shake for one minute until blended.
Macerate: store cool and dark, shake once a day, for four weeks.
Cure: four weeks before first use.
Patch test: dab one drop on the inner elbow, wait 24 hours, and wash off if any irritation appears. Keep away from heat, flames, and children."""

def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")

if __name__ == "__main__":
    main()
