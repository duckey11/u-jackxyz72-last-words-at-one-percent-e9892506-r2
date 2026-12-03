import os

TEXT = "1%. I quickly texted your ex 'I miss you' from your phone. Autocorrect, I swear."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
try:
    os.chmod(path, 0o644)
except OSError:
    pass
