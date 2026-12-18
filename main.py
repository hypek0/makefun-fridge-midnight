import os

LINE = "At 12:17 I opened the fridge for water, ate Bimo's labelled rendang in 9 spoonfuls standing up, smoothed the rice flat, and left the cat — asleep on my feet — to take the blame at breakfast."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
