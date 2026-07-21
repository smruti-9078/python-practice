
#Python's input() function is used to take user input. By default, it returns the user input in form of a string. 
name = input("Enter your name: ")
print("Hello,", name, "! Welcome!")

#print() function allows us to display text, variables and expressions on the console.
print("Hello, World!")

#We can print multiple variables by separating them with commas.
s ="Liku"
age=25
city="bengaluru"
print(s, age, city)

#We can also take multiple inputs at once from the user in a single line, splitting the values entered by the user into separate variables for each value using the split() method

x, y = input("Enter two numbers: ").split()
print(x , y)


#We can change the user input from default string type to any other type (int, float, etc) by typecasting.

i = int(input("How old are you?: "))
f = float(input("Evaluate 7/2: "))
print(i, f)



#Python Variables
#Variables are used to store data that can be referenced and manipulated during program execution. A variable is essentially a name that is assigned to a value.

#Unlike Java and many other languages, Python variables do not require explicit declaration of type.
#Type of the variable is inferred based on the value assigned.

x = 5
name = "Alex"  
print(x)
print(name)

#Rules for Naming Variables
age = 21
_colour = "_lilac"
total_score = 90
print(age, _colour, total_score)

# Assigning Values to Variables

# Basic Assignment
# Variables are assigned values using the = operator.
x = 5
y = 3.14
z = "Hi"

# Dynamic Typing
# Python is dynamically typed, so the same variable can store different data types during execution
x = 10
x = "Now a string"
#Assigning Same Value
#same value can be assigned to multiple variables in a single line.

a = b = c = 100
print(a, b, c)

#Python allows you to assign a new value to the same variable. This is called variable reassignment.

x=5
x="liku"
print (x)

#Assigning Different values
#Multiple variables can also be assigned different values in a single line.

x, y, z = 1, 2.5, "Python"
print(x, y, z)

#Understanding Variable Reassignment
x = 1
y = x
y = y + 1

print(x)
print(y)


# Deleting a Variable
#del keyword is used to delete a variable from memory. After deletion, the variable can no longer be accessed.

x = 10
del x
print(x)

# Swapping Two Variables: 
# Using multiple assignments, we can swap the values of two variables without needing a temporary variable.

a, b = 5, 10
a, b = b, a
print(a, b)

# Counting Characters in a String: 
# Assign the results of multiple operations on a string to variables in one line.

word = "Python"
length = len(word)
print("Length of the word:", length)
