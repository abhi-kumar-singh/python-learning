print('Hello, world!') #anything inside quatation marks is a string "   ",'  '
# example 1
print(6+4)

# example 2
print("5 + 3 =", 5 + 3) # we can print text and result together using a comma, to separte them

# example 3
print("Abhi", end=" ")
print("is learning Python.")
# by default, print adds a new line after printing, but we can change that using 'end' parameter

# example 4,  ( "sep", parameter defines how multiple items are separated)
print("Abhi ", " Mohan ", " Sohan ", sep= "-"    )

# practice TASK
#1= Print your name.
print("My name is", "Abhi.")

#2 Print your favorite food.
print("My favorite food is", "Chhole Bhature." ,sep=" : ")

#3 Print your city name.
print( "I live in", "Katihar. ")

#4 Print “Python is awesome!”
print("Python is awesome!")

#5 Print 5 + 9.
print("The sum of 5 and 9 is: ",5 + 9)

#6 Print “I am learning Python” and your name together.
print("I am Learning Python", "My name is Abhi.", sep=", ")

#7  Print 12 + 8, 15 - 5, 6 × 7, and 24 ÷ 3 each on a new line.

print("12 + 8 : ",12+8)
print("15 - 5 : ", 15-5)
print("6 X 7 :", 6*7)
print("24/3 : ", 24/3)

#8 Print your name and age together in one sentence.
print("My name is Abhi and I am 20 years old." )

#9 Print your favorite quote inside double quotes.
print('He said, "Learning Python is fun!"')

#10
print("*")
print("**" )
print("***")
print("****")
print( "*****")

#11 Print your first, middle, and last name in one line using end=" ".
print(" Abhishek", end=" ")   # The end parameter is used to specify what to print at the end of the output.
print("Kumar", end=" ")
print("Singh")

#12
print("Learning Python")
print("        is      ")
print("            really fun! ") 

#13 Use sep to print “A-B-C-D” from separate print arguments.
print("A","B","C","D", sep="-")

#14 Try printing “5 + 3 = 8” using text and math in the same line.
print("5 + 3 = ",5+3)

#15 Combine everything: print your name, age, city, and hobby in one line with custom separators.
print("My name is Abhishek","I am 20 years old"," I live in Katihar", "I like to read books and learn new thing.", sep=".")