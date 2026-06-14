from bhume import load

village = load("data")

truth = village.example_truths
official = village.plots

print("Truth plots:")
print(list(truth.index))

print("\nChecking...")

for pn in truth.index:
    print(
        pn,
        pn in official.index
    )