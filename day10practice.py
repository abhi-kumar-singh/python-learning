# Convert "python" to uppercase.
a = "python"
print(a.upper())

# 2. Convert "HELLO" to lowercase.
b="HELLO"
print(b.lower())

# 3. Apply .title() on "i love coding".
c="i love coding"
print(c.title())

#4. Remove spaces from both sides of " Abhi ".
d=" Abhi "
print(d.strip())

#5. Replace "India" with "Bharat" in "I live in India".

e="I live in India"
print(e.replace("India","Bharat"))\

# 6. Count how many times "a" appears in "banana".
f="banana"
print(f.count("a"))

#7= Check if "Python" starts with "Py".
print("Python".startswith("Py"))

# 8 Check if "Programming" ends with "ing".
print("Programming".endswith("ing"))

# 9 Use .find() to locate "thon" in "Python".
print("Python".find("thon"))

#10 Convert "tEacHer" to "Teacher" us
print("tEacHer".capitalize())

# Given text = " welcome to python ",
text= " welcome to python "

# remove spaces
z=text.strip()
print(z)
# make it title case
print(z.title())

# replace "Python" with "Coding"

print(z.title().replace("Python","Coding"))

# 12 Count "is" in "This is his island".
z="This is his island"
print(z.count("is"))

# 13. Replace "a" with "@" in "Data Analysis".
print("Data Analysis".replace("a","@"))

# 14 Take a messy string " heLLo WoRLd " and clean + format it to → "Hello World".
a= " heLLo WoRLd "
print(a.strip().title())

# Check whether "education" starts with "edu" and ends with "tion"
print("education".startswith("edu"))
print("education".endswith("tion"))

"""Include:

Your name → uppercase, lowercase, title case

A sentence with extra spaces → strip them

Replace words in a short paragraph

Count letters in any given word

Find the index of a substring using .find()"""