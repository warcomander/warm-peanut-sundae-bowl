"""Write the five-minute high-protein snack bowl recipe to /output/entry.txt.

The bowl: peanut butter warmed until it pours like fudge over ice-cold
Greek yogurt, banana and crushed salted peanuts, dusted with cinnamon.
Hot against cold, salty against sweet, crunchy against creamy -- a
sundae that happens to carry 33g of protein, in three minutes.
"""

import os

ENTRY = (
    "Warm peanut butter 20s till it pours like fudge over ice-cold Greek "
    "yogurt, banana, crushed salted peanuts; dust cinnamon: hot-cold "
    "salty-sweet sundae, 33g protein, 3 min."
)


def main():
    # The grader provides /output; fall back to the working directory
    # when it is absent or not writable (local runs).
    for out_dir in ("/output", "."):
        if not os.path.isdir(out_dir):
            continue
        try:
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(ENTRY + "\n")
            return
        except OSError:
            continue
    raise OSError("no writable output directory")


if __name__ == "__main__":
    main()
