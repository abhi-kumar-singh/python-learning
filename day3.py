# What is input
# input() allows the user to type something into the program.

# example variable = input("message for the user: ")

name = input("Enter your name: ")
print("Hello",name)

# input() ALWAYS returns string (str) — even if you type a number.
x=input("Enter a number: ")
print(type(x))

# Type conversion
age = int(input("Enter your age: ")) # converting the input string to an integer
price = float(input("Enter the price: ")) # converting the input string to a float
num = str(123) # converting the integer 123 to a string

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Sum: ",a+b)
print("product: ", a*b)