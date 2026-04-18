#!/bin/zsh

# 0. Allow the script to use aliases
source ~/.zshrc

# 1. Create the directory (no error if it exists)
mkdir -p old

# 2. Move files into the directory
mv rus.vtt old/
mv eng.vtt old/

# 3. Run your processing commands
subs_merge old/eng.vtt old/rus.vtt white yellow old/origin.vtt
subs2text old/eng.vtt eng.txt
rm_hyphen eng.txt eng.txt
enumerate eng.txt eng.txt

# 4. Launch
astro eng.txt rus.txt old/origin.vtt
