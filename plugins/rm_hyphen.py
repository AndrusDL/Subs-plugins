#!/usr/bin/env python3
import argparse
import re
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Remove leading bullet dashes from each line.")
    parser.add_argument("input_file", help="Path to input text file")
    parser.add_argument("output_file", help="Path to output text file")
    args = parser.parse_args()

    text = Path(args.input_file).read_text(encoding="utf-8")
    result = re.sub(r"^\s*-\s*", "", text, flags=re.M)
    Path(args.output_file).write_text(result, encoding="utf-8")


if __name__ == "__main__":
    main()
