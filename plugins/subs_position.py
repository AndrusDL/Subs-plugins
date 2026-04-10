#!/usr/bin/env python3
import re
import sys

def modify_vtt_positions(input_file, output_file, position='10%', align='start', line='85%'):
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Add STYLE block after WEBVTT header if not exists
    style_block = """STYLE
::cue {
  color: yellow;
  text-shadow: 1px 1px 2px black; /* Black outline for readability */
}
"""
    
    # Insert STYLE after WEBVTT (but before first timestamp)
    if 'WEBVTT' in content and not '::cue' in content[:content.find('\n00:')]:
        webvtt_pos = content.find('WEBVTT')
        insert_pos = content.find('\n', webvtt_pos) + 1
        content = content[:insert_pos] + '\n' + style_block + content[insert_pos:]
    
    # Pattern for cue headers (your format)
    pattern = r'^(\d{2}:\d{2}:\d{2}\.\d{3} --> \d{2}:\d{2}:\d{2}\.\d{3})(?:\s+(?:align:.+?position:.+?))?'
    replacement = r'\1 position:{} align:{} line:{}'.format(position, align, line)
    
    modified = re.sub(pattern, replacement, content, flags=re.MULTILINE)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(modified)
    
    print(f"Modified {input_file} -> {output_file}")
    print(f"Position: {position}, Align: {align}, Line: {line}")
    print("Added yellow color via ::cue CSS")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python vtt_position.py input.vtt output.vtt [position] [align] [line]")
        print("Default position, align, line = (50%, center, 0)")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    position = sys.argv[3] if len(sys.argv) > 3 else '50%'
    align = sys.argv[4] if len(sys.argv) > 4 else 'center'
    line = sys.argv[5] if len(sys.argv) > 5 else '0'
    
    modify_vtt_positions(input_file, output_file, position, align, line)
