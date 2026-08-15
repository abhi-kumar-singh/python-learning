s="Python"
print(s[0]) 
print(s[3])
print(s[-1])
print(s[-4])

#Print the 1st, 3rd, and last character of "Abhishek".
a="Abhishek"
print(a[0]) # 'A'
print(a[2]) # 'h'
print(a[-1])

'''Given word = "Learning", print: '''
word="Learning"

# first letter
print(word[0])

# last letter
print(word[-1])

#Write a string and print each character using indexes.
b="Abhi"
print(b[0])
print(b[1])
print(b[2])
print(b[3])

#Try accessing an index that doesn’t exist and observe the error.
# print(b[8]) #ndexError: string index out of range

# For s = "Python" print:
s="Python"
print(s[0:3])
print(s[2:6])
print(s[:4])
print(s[3:])

#Extract "Aby" from "Abyss" using slicing.
es="Abyss"
print(es[:3])

#  Extract "hon" from "Python".
print("Python"[-3:])

#Print the first 4 characters and last 3 characters of any string
name="Abhishek"
print(name[:4])
print(name[-3:])


# Create a string and display half of it using slicing.



# Reverse "Python" using slicing.
print("Python"[::-1])

#Print every 2nd character of "ABCDEFGHIJK" using step slicing.
print("ABCDEFGHIJK"[::2])

#Extract "ton" from "Button" with negative indexing.
print("Button"[-3:])

#Slice "Programming" to get "gram".
print("Programming"[3:7])

#Slice "Environment" to get:
print("Enviroment"[3:7])# "iron"

print("Enviroment"[-4:]) # "ment"

print("Enviroment"[:3]) # "Env"

"""HOMEWORK    Define a string "PythonProgramming".

Print:

first 6 letters

last 5 letters

middle 4 letters

Print the string reversed.

Print the string with step 2.

Slice the string into 3 equal parts (as close as possible)."""