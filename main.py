import os

LINE = "You just emailed a PDF to yourself. Merge, split, compress instead — 0 uploads, free. fasthan.com"

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)