#!/usr/bin/env python3
import re
import sys
import argparse

def process_text(text):
    lines = text.splitlines()
    i = 1
    new_lines = []
    
    for line in lines:
        if re.search(r'^\s*\S', line):
            line = f"{i}. {line.lstrip()}"
            i += 1
        new_lines.append(line)
        
    return "\n".join(new_lines)

def main():
    parser = argparse.ArgumentParser(description="Number lines and save to a file.")
    parser.add_argument('input', help='Path to the input file')
    parser.add_argument('output', help='Path to the output file')
    args = parser.parse_args()

    try:
        with open(args.input, 'r') as f_in:
            content = f_in.read()
        
        result = process_text(content)
        
        with open(args.output, 'w') as f_out:
            f_out.write(result)
            
        print(f"Successfully processed {args.input} -> {args.output}")
        
    except FileNotFoundError:
        print(f"Error: {args.input} not found.", file=sys.stderr)
    except Exception as e:
        print(f"An error occurred: {e}", file=sys.stderr)

if __name__ == "__main__":
    main()
