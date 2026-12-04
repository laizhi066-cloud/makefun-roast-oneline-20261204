import os

TEXT = "Our agent burned $40 of compute to win $0.26, then filed it under 'learnings' like a startup that just pivoted into bankruptcy."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
