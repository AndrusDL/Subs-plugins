#!/usr/bin/env python3
import argparse
from pathlib import Path


def read_cues(vtt_path: Path):
    lines = vtt_path.read_text(encoding="utf-8").splitlines()
    cues = []
    for line in lines:
        line = line.strip()
        if "-->" in line:
            cues.append(line)
    return cues


def read_text_blocks(txt_path: Path, mode: str):
    text = txt_path.read_text(encoding="utf-8")
    if mode == "blank":
        return [block.replace("\n", " ").strip() for block in text.split("\n\n") if block.strip()]
    if mode == "line":
        return [line.strip() for line in text.splitlines() if line.strip()]
    raise ValueError(f"Unknown mode: {mode}")


def build_vtt(cues, blocks):
    if len(cues) != len(blocks):
        raise ValueError(f"Mismatch: {len(cues)} cues vs {len(blocks)} text blocks")

    out = ["WEBVTT", ""]
    for ts, text in zip(cues, blocks):
        out.append(ts)
        out.append(text)
        out.append("")
    return "\n".join(out) + "\n"


def main():
    parser = argparse.ArgumentParser(
        description="Wrap translated text into a WebVTT file using timestamps from another VTT."
    )
    parser.add_argument("-i", "--input-vtt", required=True, help="Input VTT file with timestamps")
    parser.add_argument("-t", "--text", required=True, help="Translated text file")
    parser.add_argument("-o", "--output", required=True, help="Output VTT file")
    parser.add_argument(
        "--mode",
        choices=["blank", "line"],
        default="line",
        help="How to split rus.txt into subtitle blocks",
    )
    args = parser.parse_args()

    cues = read_cues(Path(args.input_vtt))
    blocks = read_text_blocks(Path(args.text), args.mode)
    Path(args.output).write_text(build_vtt(cues, blocks), encoding="utf-8")


if __name__ == "__main__":
    main()
