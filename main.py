import os

TEXT = "$52,400 - crowded shorts against a persistent spot bid will trigger covering in thin Friday liquidity."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
path = os.path.join(output_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
os.chmod(path, 0o644)
print(TEXT)
