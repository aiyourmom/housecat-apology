import os

TEXT = "I apologise for the coffee on your keyboard, but you left a warm flat surface in my sunbeam and expected me to walk around it like some kind of dog."


def main():
    if not 1 <= len(TEXT) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(TEXT))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
