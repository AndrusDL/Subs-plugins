#!/bin/zsh

# 0. Allow the script to use aliases
source ~/.zshrc

denumerate rus.txt rus.txt
text2subs -i old/eng.vtt -t rus.txt -o rus.vtt --mode blank
subs_merge old/eng.vtt rus.vtt yellow white eng.vtt

cp eng.vtt old/ai_bottom.vtt
subs_position eng.vtt eng.vtt

mv rus.txt old/rus_ai.txt
mv eng.txt old/
mv rus.vtt old/rus_ai.vtt
