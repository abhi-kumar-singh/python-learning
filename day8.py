#   STRINGS BASICS
# Strings are sequences of characters enclosed in quotes.
# You can use single quotes (' '), double quotes (" "), or triple quotes (''' ''' or """ """).
print("Hello Python!")
message="I am Learning Python"
print(message)

# Triple quotes are used for multi-line strings.

# multi_line_string = start with triple quotes
multi_line_string = '''This is a multi-line
string that spans multiple lines.'''
print(multi_line_string)

# combining strings: concatenation, you can combine strings using the + operator.
first="Abhi"
last="Kumar"
print(first)
full= first +" " + last # concatenation 
print(full)
"""You can only add string + string
not string + number."""

# repetition: You can repeat strings using the * operator.
print("Hi "*5) 

#Escape sequences: Special characters in strings that start with a backslash (\).
print("Hello\nWorld")  # New line
print("Hello\tWorld")  # Tab space
print("He said, \"Hello!\"")  # Double quote inside string 
print('It\'s a beautiful day!')  # Single quote inside string

#. Length of a String — len() counts the numbers of characters in a string.
name="Abhishek"
print(len(name))
# print the length of the string "Abhishek"
