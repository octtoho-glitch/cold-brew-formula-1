import os

# Ratio check: 80g:640g is a 1:8 concentrate; 1:1 dilution gives 1:16 in the glass.
TEXT = (
    "80g coffee, coarse as breadcrumbs, + 640g cold water; steep 16 hours, "
    "filter gently, dilute 1:1 with water or milk. Secret: never squeeze the "
    "grounds\u2014bitterness lives there."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
