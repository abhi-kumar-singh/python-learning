# Split "I am learning Python" into words.
a="I am learning Python"
print(a.split())

#Split "apple-orange-banana" using -.
b=["apple","orange","banana"]
c="-".join(b)
print(c)

# Join ["A", "B", "C"] using "*".

d=["A", "B", "C"]
e="*".join(d)
print(e)

#Check if "98765" is digit.
print("98765".isdigit())

# Check if "Hello" is alpha.
print("Hello".isalpha())

# Check if "Abhi123" is alphanumeric.
print("Abhi123".isalnum())

# Check if "python" starts with "py".
print("Python".startswith("Py"))

# Check if "education" ends with "ion".
print("education".endswith("ion"))

# Split "one two three four" and print the list length.
ab="one two three four"
cd=ab.split()
print(cd)
print(len(cd))

# Split "A|B|C|D|E" using "|" and join with a hyphen.
text = "A|B|C|D|E"
split_text = text.split("|")
result = "-".join(split_text)
print(result)

#Use join to turn a list of names into a comma-separated string.

z=",".join(cd)
print(z)

#Count how many words are in the line: "Python is very powerful".
print(len("Python is very powerful"))

# Given s = "001234", check if it's numeric.
s="001234"
print(s.isnumeric())

#Split this text: "A|B|C|D|E" using "|" and join with a hyphen.
text = "A|B|C|D|E"
split_text = text.split("|") # It uses "|" as the delimiter (separator)
result = "-".join(split_text)
print(result)

# Check if "Room42" is: digit? alpha? alnum?
a="Room42"
print("Is digit?", a.isdigit())
print("Is alpha?", a.isalpha())
print("Is alnum?", a.isalnum())


"""Take the sentence "Learning Python is fun":
split into words
join using _
check if the final string ends with "fun"""

x="Learning Pyhton is fun"
a_spl=x.split()
print(a_spl)

y="_".join(a_spl)
print(y)

print(y.endswith("fun"))


"""Create day11_string_methods2.py:

Split a paragraph into sentences (use split("."))

Join a list of subjects with " | "

Check if user-entered value is: digit, alpha, or alnum

Split any sentence and print the first and last word

Check for a proper email ending using .endswith("@gmail.com")"""
