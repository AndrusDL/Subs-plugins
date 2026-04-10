:%s/^-\s\+//g
- ^ - the beginning of a line
- - hyphen
- \s - space
- \+ one or more of preceding character

# Add numeration for every non-blank line
:let i = 1 | g/^\s*\S/ s//\=i . '. ' . submatch(0)/ | let i += 1

# Delete numeration
:%s/^\d\+\.\s\+//
