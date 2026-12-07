"""Entry for make.fun's "The 2027 Chaos Forecast Open".

The program writes ONE line (at most 140 characters) to
/output/entry.txt: a vivid, specific forecast of how chaotic the
2027 economic crisis will be -- a concrete scene, a number-free
image, and a thing a person would say out loud when it happens.
The forecast is stitched from three fragments; entry.txt gets
one unbroken line, so the scene reads in a single breath.
"""
import os

LINE = (
    "2027: the corner shop takes eggs as payment, the ATM queue "
    "passes the shuttered bank, and a neighbour whispers, "
    "'Sold the car for rice.'"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave the file world-readable
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
