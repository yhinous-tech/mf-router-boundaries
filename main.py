import argparse
import os
import sys

LINE = "I gave you ninety-nine percent; the last one is where I keep my boundaries."


def write_entry(output_dir):
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the make.fun entry line to entry.txt.")
    parser.add_argument(
        "--output-dir",
        default=None,
        help="Directory to write entry.txt into (overrides MAKEFUN_OUTPUT_DIR).",
    )
    args = parser.parse_args(argv)
    output_dir = args.output_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        write_entry(output_dir)
    except OSError as exc:
        print(f"error: could not write entry to {output_dir!r}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
