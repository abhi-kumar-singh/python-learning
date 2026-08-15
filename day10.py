# DAY 10   STRING METHODS-1
# .upper()- convert to uppercase

name="Abhishek"
print(name.upper())

# .lower()- convert to lowercase
t1="PYTHON"
print(t1.lower())

#.title() — Capitalize first letter of every word
msg="my name is Abhi"
print(msg.title())

# .strip()- remove spaces from BOTH sides
s="   Abhi   "
print(s.strip())

#.lstrip()- Left side spaces removed
print(s.lstrip())

#  .rstrip() # Right side spaces removed
print(s.rstrip())

# .replace(old, new) — Replace words or letters

text="I love you"
print(text.replace("you","Python"))

print("banano".replace("o","a"))

#  .count(substring) - Count the occurences
name="Banana"
print(name.count("a"))

# .startwith() 
print(name.startswith("Ba")) # print tru if it starts with "Ba"
# endswith(" ")

print(name.endswith("na"))

# .find("substring") # find the firt occurence index

print(name.find("n"))

# .Capitalize() # converts the first letter to Capital and rest lower
msg="hELLO"
print(msg.capitalize())