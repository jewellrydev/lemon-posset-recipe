import os

ENTRY = "Warm 300ml cream + 75g sugar, whisk in 1 lemon's juice off the heat, chill 3h in espresso cups: the acid sets it to silk — a £14 hotel posset for pennies."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
print(len(ENTRY))
