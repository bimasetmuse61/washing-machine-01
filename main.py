import os

LINE = "Confession: I don't eat your socks \u2014 I keep one per load as rent. The lint trap is my tip jar, and frankly, you're behind on payments."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
