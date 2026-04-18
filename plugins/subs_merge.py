#!/usr/bin/env python3
import argparse
import re
import sys

def parse_vtt(file_path):
    """Simple parser to extract timestamps and text blocks."""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split by double newline to separate subtitle cues
    blocks = re.split(r'\n\s*\n', content.strip())
    cues = []
    
    # Matches WebVTT timestamp format: 00:00:01.000 --> 00:00:04.000
    time_pattern = re.compile(r'(\d{2}:\d{2}:\d{2}\.\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2}\.\d{3})')

    for block in blocks:
        lines = block.splitlines()
        for i, line in enumerate(lines):
            match = time_pattern.search(line)
            if match:
                start, end = match.groups()
                text = " ".join(lines[i+1:])
                cues.append({'start': start, 'end': end, 'text': text})
                break
    return cues

def main():
    parser = argparse.ArgumentParser(description='Merge two VTT files with distinct colors.')
    parser.add_argument('eng_vtt', help='Path to English VTT')
    parser.add_argument('rus_vtt', help='Path to Russian VTT')
    parser.add_argument('eng_color', help='Color for English (e.g., white or #FFFFFF)')
    parser.add_argument('rus_color', help='Color for Russian (e.g., yellow or #FFFF00)')
    parser.add_argument('output_vtt', help='Output filename')

    args = parser.parse_args()

    eng_cues = parse_vtt(args.eng_vtt)
    rus_cues = parse_vtt(args.rus_vtt)

    # Use the English file as the primary timing reference
    with open(args.output_vtt, 'w', encoding='utf-8') as f:
        f.write("WEBVTT\n\n")
        
        # Add the STYLE block for Safari/WebVTT compatibility
        f.write("STYLE\n")
        f.write(f"::cue(.eng) {{ color: {args.eng_color}; }}\n")
        f.write(f"::cue(.rus) {{ color: {args.rus_color}; }}\n\n")

        # Zip both cues together (assumes they are roughly synced by index)
        for i in range(min(len(eng_cues), len(rus_cues))):
            e = eng_cues[i]
            r = rus_cues[i]
            
            f.write(f"{e['start']} --> {e['end']}\n")
            f.write(f"<c.eng>{e['text']}</c>\n")
            f.write(f"<c.rus>{r['text']}</c>\n\n")

    print(f"Successfully merged into {args.output_vtt}")

if __name__ == '__main__':
    main()
