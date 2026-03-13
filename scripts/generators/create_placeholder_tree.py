from pathlib import Path

root = Path("generated-placeholder-tree")
paths = ["docs", "templates", "examples"]
for p in paths:
    (root / p).mkdir(parents=True, exist_ok=True)
    (root / p / ".gitkeep").write_text("")
print(f"Created placeholder tree at: {root}")
