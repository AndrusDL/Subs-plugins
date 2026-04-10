#!/usr/bin/env python3
import re
import argparse
import sys

def parse_vtt(input_path, output_path):
    # Pattern to catch timestamps
    timestamp_pattern = re.compile(r'\d{2}:\d{2}:\d{2}.\d{3} --> \d{2}:\d{2}:\d{2}.\d{3}')
    
    try:
        with open(input_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            
        clean_blocks = []
        current_block = []

        for line in lines:
            line = line.strip()
            
            # If we hit a timestamp, it means a new block of text is starting
            if timestamp_pattern.search(line):
                if current_block:
                    # JOIN WITH NEWLINE instead of space to keep rows consecutive
                    clean_blocks.append(" ".join(current_block))
                    current_block = []
                continue
            # Skip the header, empty lines, and numeric IDs
            if not line or line == "WEBVTT" or line.isdigit():
                continue
            
            # Remove any inline styling like <v Narrator> or <b>
            line = re.sub(r'<[^>]+>', '', line)
            current_block.append(line)
            
        # Add the very last block if it exists
        if current_block:
            clean_blocks.append(" ".join(current_block))

        # Write to file with double newlines between blocks
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write("\n\n".join(clean_blocks))
            
        print(f"Success: Separated text saved to {output_path}")

    except FileNotFoundError:
        print(f"Error: The file '{input_path}' was not found.")
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="Extract plain text from .vtt with spacing.")
    parser.add_argument("input", help="The source .vtt file")
    parser.add_argument("output", help="The destination .txt file")
    
    args = parser.parse_args()
    parse_vtt(args.input, args.output)

if __name__ == '__main__':
    main()
