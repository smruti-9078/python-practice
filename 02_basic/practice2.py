#Python Variables
#Variables are used to store data that can be referenced and manipulated during program execution. A variable is essentially a name that is assigned to a value.

#Unlike Java and many other languages, Python variables do not require explicit declaration of type.
#Type of the variable is inferred based on the value assigned.

x = 5
name = "Alex"  
print(x)
print(name)

#Assigning Same Value
#same value can be assigned to multiple variables in a single line.

a = b = c = 100
print(a, b, c)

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