import os

ENTRY = (
    "Your session has expired. Please log in again. We saved your "
    "preferences, including the one where you preferred not to be logged out."
)

assert len(ENTRY) <= 199
assert "\n" not in ENTRY

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
