# .swapcase() — Swap Upper ↔ Lower Case
text="HeLLo"
print(text.swapcase())

#  .center(width) — Center-align text
# it Adds spaces on both sides to make the text centered inside a given width.
print(text.center(50))

#.ljust(width) — Left-align text

print(text.ljust(35))

# .rjust(width) — Right-align text
print(text.rjust(40))

# .zfill(width) — Add leading zeros (for numbers as text)
# useful for invoices numberr// id number// roll numbers
num="45"
print(num.zfill(8))