import os
import sys

ENTRY = (
    "I held 47 ornaments, 300 lights and a star all night, plus a wet mitten "
    "some kid hung on me at nine, and at 6:03 a.m. somehow I'm the fire hazard."
)


def output_path():
    if len(sys.argv) > 1:
        return sys.argv[1]
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
