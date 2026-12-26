import os

recipe = "Mix 250g flour, 2 tsp baking powder, 1/2 tsp baking soda, pinch salt; in 300ml buttermilk, 1 egg, 30g butter, lumps ok; rest 10 min; medium heat; flip when bubbles pop and edges set; never press down."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(recipe + "\n")

with open("/output/entry.txt") as f:
    content = f.read()

lines = content.rstrip("\n").count("\n") + 1
print(f"Character count (excluding newline): {len(recipe)}")
print(f"Line count: {lines}")
print(f"Content: {recipe}")
