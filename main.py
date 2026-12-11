from pathlib import Path

line = (
    "Lemon posset: simmer 600ml cream + 150g sugar 3 min, whisk in juice of "
    "2 lemons, chill 4h in small cups — the acid sets it silky, like a £14 hotel dessert."
)

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n", encoding="utf-8")
print(line)
print(len(line))
