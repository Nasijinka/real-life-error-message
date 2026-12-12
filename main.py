import os

LINE = (
    "ERR_SOCK_404: Left sock not found; entered the dryer as a pair, "
    "exited single, and now refuses to discuss the dryer."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
