"""Session expired: a polite notice that contradicts itself.

The first two sentences copy the standard login-wall wording exactly,
so the third can undercut it: preferences were saved, including the
preference not to be logged out. The humor depends on that deadpan
order -- reassurance first, self-own last -- and on never naming a
product, since every reader has met this dialog somewhere.
"""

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
