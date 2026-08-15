# strings method 2

# .split()- converts string- list of words
text="I love Python"
print(text.split())

# custom separtor
data= "apple,mango,banana"
print(data.split(","))

# . join()= join list string  /// opposite of split
words=['I','Love','Python']
sentence = " ".join(words) # in double quote we can fill any joining operators or symbols
print(sentence)

a="-".join(["A","B","C"])
print(a)

# .isdigit()= check if all charcters are digits
print("12345".isdigit()) # true

# it is useful for checking roll numbers, phone numbers, numeric IDs

# isalpha.() check if all the charcters are alphabet

print("Abhi".isalpha())

print("Abhi12".isalpha())

# isalnum()- checks if letters + digits ( no symbols)

print("Abhi123".isalnum())
print("Abhi#123".isalnum())
# used in usernames passwords/ IDs

# startswith & .endswith()
text= "Programming"
print(text.startswith("Pro"))
print(text.endswith("ing"))

#  EXAMPLES
s= "    Abhi123   "
s=s.strip()
if s.isalnum():
    print("Valid username")
else:
    print("Invalid username")