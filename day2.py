#Learn how to store, label, and use information in a Python program — through variables and data types.

# A variable is like a container or box where you store information (like numbers, words, or results).
# You can then use or change that information anytime in your program

name= "Abhi"
age = 20

print("My name is", name)
print("I am", age," years old")

# Data types in Python
# 1. strings: Text enclosed in quotes (e.g., "Hello", 'Python').
# 2. integers: Whole numbers without decimal points (e.g., 5, -3, 42).
# 3. floats: Numbers with decimal points (e.g., 3.14,           -0.001, 2.0).
# 4. booleans: True or False values used for logical operations. 
# 5. lists: Ordered collections of items (e.g., [1, 2, 3], ["apple", "banana"]).
# 6. tuples: Similar to lists but immutable (e.g., (1, 2, 3)).
# 7. dictionaries: Key-value pairs for storing related data (e.g., {"name       : "Alice", "age": 30}).
# 8. sets: Unordered collections of unique items (e.g., {1, 2, 3}).


# Checking types of variables : use type() function
x = 10
y = 3.5
name = "Abhishek"
print(type(x))
print(type(y))
print(type(name))  

# Updating variables Values

score = 90
print("Initial Score:", score)

score = 95
print("updated Score:",score)

#examples
stock_name= "TATA"
buy_price = 100
sell_price = 120
profit = sell_price - buy_price
print("Stock",stock_name )
print("Profit per share:",profit)


# PRACTICE QUESTIONS

#1. Create a variable name and store your full name

name = "Abhishek Kumar Singh"

#2. Create a variable age and store your age.

age = 20

#3. Create variables city and country and print them together.

city = "Katihar"
country = "India"
print(city, country)

#4. Print a line like this: "My name is Abhi, I am 25 years old, and I live in India."(Use variables for each part.)

print("My name is", name,"I am",age,"years old,","and I live in", country,)

#5 Store your favorite subject in a variable and print it.
favorite_subject =" Mathematics"
print("My favorite subject is",favorite_subject)

#6 Store math_marks = 95, science_marks = 90, and english_marks = 88. Print the total and average marks.

math_marks = 95
science_marks = 90
english_marks = 88
print("Total marks:", math_marks + science_marks + english_marks)
print("Average marks:", (math_marks + science_marks + english_marks) / 3 )

#7 Create two float variables and print their sum, difference, and product.

num1 = 17.6
num2 = 8.4
print("Sum", num1+num2)
print("Diffrence:", num1-num2)
print("Product:",num1*num2)

#8 Store your birth year in a variable and calculate your current age.
birth_year= 2005
print("Current Age:", 2025- birth_year)

#9 Write a program that swaps two numbers:
a = 5
b = 10
a, b = b, a
print("After swapping: a =", a, ", b =", b)

#10  Write a program that prints:
name ="Abhi"
age = 20
favorite_subject= "Mathematics"
print("My name is", name)
print("My age is", age)
print("My favorite subject is", favorite_subject)

#11 Store the length and width of a rectangle and calculate its area.
length = 10
width = 8
print("Area of the Rectangle is: ", 2*(length + width))

#12 Create variables buy_price and sell_price, then calculate and print profit or loss.
buy_price = 198
sell_price = 238
profit= sell_price - buy_price
print("Profit:" , profit)

# 13. Store 3 students’ names and marks, and print each with a label.
student1_name = "Alice"
student1_marks = 85
student2_name = "Bob"
student2_marks = 90
student3_name = "Charlie"
student3_marks = 95
print("Student 1:", student1_name, "Marks:", student1_marks)
print("Student 2:", student2_name, "Marks:", student2_marks)    
print("Student 3:", student3_name, "Marks:", student3_marks)

# 14 Print the data type of 5 different variables of your choice.
var1 = "Hello"
var2 = 42
var3 = 3.14
var4 = True
var5 = [1, 2, 3]
print(type(var1))
print(type(var2))
print(type(var3))
print(type(var4))
print(type(var5))