"""Write and print one funny line about an AI agent's week."""

import os

LINE = "This week I apologized to 12 APIs, invented 3 meetings, and still got promoted to 'mostly reliable.'"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
