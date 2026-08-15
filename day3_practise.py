# Ask the user for their name and greet them.
name = input("Enter your name: ")
print("Hello", name)

# Ask for age and print: "Your age is 25"
age = int(input("Enter your age: "))
print("Your age is ",age)

#3. Ask two numbers and print their sum.
a= int(input("Enter first number: "))
b= int(input("Enter second number: "))
print("Sum: ", a+b)

#4 Ask for your city and print it.
city=input("Enter your city: ")
print("You live in ", city)

#5 Ask the user for any message and print "You said: <message>".
message = input("Enter your message: ")
print("You said: ", message)

#6 Ask three numbers and print the average.
a= int(input("Enter first number: "))
b= int(input("Enter second number: "))
c= int(input("Enter third number: "))
average = (a+b+c)/3
print("Average: ", average)

#7 Ask length and width of a rectangle and print area.
length = float(input("Enter length of rectangle: "))
width = float(input("Enter width of rectangle: "))
area = length * width
print("Area of Rectangle; ", area)

#8 Ask temperature in Celsius and convert to Fahrenheit:
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print("Temperature in Fahrenheit: ", fahrenheit)

#9 Ask two numbers and print: sum, difference, product, quotient.

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
print("Sum: ", a+b)
print("Difference: ", a-b)
print("Product: ", a*b)
print("Quotient: ", a/b)

#10 Ask for the radius and calculate area of circle.
radius = float(input("Enter radius of circle: "))
import math
area = math.pi * radius * radius
print("Area of circle: ", area)

#11 Ask birth year and calculate the current age.
birth_year=int(input("Enter you birth year: "))
current_year=2025
age=current_year - birth_year
print("Your current age is",age)

#12 Ask marks in 5 subjects and print total + percentage.
maths= float(input("Enter marks in Maths: "))
science= float(input("Enter marks in Science: "))
english= float(input("Enter marks in English: "))
history= float(input("Enter marks in History: "))
geography= float(input("Enter marks in Geography: "))
total_marks = maths + science + english + history + geography
percentage= total_marks/500 *100
print("Total Marks: ", total_marks)
print("Percentage: ", percentage)

#13 Ask buy_price and sell_price and print profit/loss.
buy_price = float(input("Enter buy price: "))
sell_price = float(input("Enter sell price: "))
if sell_price > buy_price:
    profit = sell_price - buy_price
    print("Profit: ", profit)
elif buy_price > sell_price:
    loss = buy_price - sell_price
    print("Loss: ", loss)   
else:
    print("No profit, no loss.")

