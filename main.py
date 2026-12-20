import os

ENTRY = "Whisk a soft egg into the final 40 seconds, add chili crisp and scallion greens, and the broth turns silky, fiery, restaurant-rich."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
