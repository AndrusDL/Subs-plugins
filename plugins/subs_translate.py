#!/usr/bin/env python3
import re
import argparse
import sys
import os
from openai import OpenAI

# Pipeline Functions
def subs2text(vtt_content):
    lines = vtt_content.splitlines()
    text_lines = []
    for line in lines:
        if '-->' in line or not line.strip() or line.strip().upper() == 'WEBVTT':
            continue
        text_lines.append(line.strip())
    return text_lines

def rm_hyphen(lines):
    return [line.lstrip('- ').strip() for line in lines]

def enumerate_subs(lines):
    return [f"{i+1}. {line}" for i, line in enumerate(lines)]

def translate_with_llm(lines, api_key, model="gpt-4o"):
    client = OpenAI(api_key=api_key)
    prompt = "Translate the following enumerated English subtitles to Russian. Retain the numbering (e.g., 1. Text):\n\n" + "\n".join(lines)
    
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices.message.content.strip().splitlines()

def denumerate_subs(lines):
    return [re.sub(r'^\d+\.\s*', '', line) for line in lines]

def text2subs(translated_lines, original_vtt):
    orig_lines = original_vtt.splitlines()
    new_vtt = []
    text_idx = 0
    for line in orig_lines:
        if '-->' in line or line.strip().upper() == 'WEBVTT':
            new_vtt.append(line)
        elif not line.strip():
            new_vtt.append("")
        else:
            if text_idx < len(translated_lines):
                new_vtt.append(translated_lines[text_idx])
                text_idx += 1
    return "\n".join(new_vtt)

# CLI Main Logic
def main():
    parser = argparse.ArgumentParser(description="Translate .vtt subtitles using an LLM.")
    parser.add_argument("input", help="Path to the input eng.vtt file")
    parser.add_argument("-o", "--output", help="Path to output file (default: input_rus.vtt)")
    parser.add_argument("-k", "--key", help="OpenAI API Key (or set OPENAI_API_KEY env var)")
    parser.add_argument("-m", "--model", default="gpt-4o", help="Model name (default: gpt-4o)")

    args = parser.parse_args()

    # Priority: CLI flag > Environment Variable
    api_key = args.key or os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("Error: API key missing. Use --key or set OPENAI_API_KEY.")
        sys.exit(1)

    output_path = args.output or args.input.replace(".vtt", "_rus.vtt")

    try:
        with open(args.input, 'r', encoding='utf-8') as f:
            original_content = f.read()

        print(f"[*] Processing {args.input}...")
        raw = subs2text(original_content)
        clean = rm_hyphen(raw)
        numbered = enumerate_subs(clean)

        print(f"[*] Sending {len(numbered)} lines to {args.model}...")
        translated_numbered = translate_with_llm(numbered, api_key, args.model)
        
        final_lines = denumerate_subs(translated_numbered)
        final_vtt = text2subs(final_lines, original_content)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(final_vtt)
        
        print(f"[+] Success! Saved to {output_path}")

    except Exception as e:
        print(f"[-] Error: {e}")

if __name__ == "__main__":
    main()
