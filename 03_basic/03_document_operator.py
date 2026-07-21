# In Python programming, Operators in general are used to perform operations on values and variables.

# Operators: Special symbols like -, + , * , /, etc.
# Operands: Value on which the operator is applied.

# Arithmetic Operators
# Arithmetic operators are used to perform basic mathematical operations like addition, subtraction, multiplication and division.

a = 15
b = 4

print("Addition:", a + b)  

print("Subtraction:", a - b) 

print("Multiplication:", a * b)  

print("Division:", a / b) 

print("Floor Division:", a // b)  

print("Modulus:", a % b) 

print("Exponentiation:", a ** b)


# Comparison Operators
# Comparison(or Relational) operators compares values. It either returns True or False according to the condition.

a = 13
b = 33

print(a > b)
print(a < b)
print(a == b)
print(a != b)
print(a >= b)
print(a <= b)

# Logical Operators
# Logical operators perform Logical AND, Logical OR and Logical NOT operations. It is used to combine conditional statements.

a = True
b = False
print(a and b) #and
print(a or b) #or
print(not a) #not

# Bitwise Operators
# Bitwise operators act on bits and perform bit-by-bit operations. These are used to operate on binary numbers.

a = 10
b = 4

print(a & b) #bitwise AND
print(a | b) #bitwise OR
print(~a) #bitwiseNOT
print(a ^ b) #bitwise XOR
print(a >> 2) #bitwise write shift (10 // (2**2))
print(a << 2) #bitwise left-shift (10 * (2**2))

# -----------------------------------------------------------------------------------------------------------

# Assignment Operators
# Assignment operators are used to assign values to the variables. This operator is used to assign the value of the right side of the expression to the left side operand.
a = 10
b = a
print(b)
b += a
print(b)
b -= a
print(b)
b *= a
print(b)
b <<= a
print(b)


# Identity Operators
# "is" and "is not" are the identity operators and both are used to check if two values are located on the same part of the memory. Two variables that are equal do not imply that they are identical. 

# is          True if the operands are identical 
# is not      True if the operands are not identical 

a = 10
b = 10
c = a

print(a is not b)
print(a is c)

# Membership Operators
# "in" and "not in" are the membership operators that are used to test whether a value or variable is in a sequence.

# in            True if value is found in the sequence
# not in        True if value is not found in the sequence

x = 24
y = 20
my_list = [10, 20, 30, 40, 50]

if (x not in my_list):
    print("x is NOT present in given list")
else:
    print("x is present in given list")

if (y in my_list):
    print("y is present in given list")
else:
    print("y is NOT present in given list")


# Ternary Operator
# Ternary operators also known as conditional expressions are operators that evaluate something based on a condition being true or false. It was added to Python in version 2.5. 

# It simply allows testing a condition in a single line replacing the multiline if-else, making the code compact.

# Syntax :  [on_true] if [expression] else [on_false] 

a, b = 10, 20
min = a if a < b else b

print(min)

# Precedence and Associativity of Operators
# Operator precedence and associativity determine the priorities of the operator.

# Operator Precedence
# This is used in an expression with more than one operator with different precedence to determine which operation to perform first.

expr = 10 + 20 * 30
print(expr)
name = "Alex"
age = 1

if name == "Alex" or name == "John" and age >= 2:
    print("Hello! Welcome.")
else:
    print("Good Bye!!")


# Operator Associativity
# If an expression contains two or more operators with the same precedence then Operator Associativity is used to determine. It can either be Left to Right or from Right to Left.

print(100 / 10 * 10)
print(5 - 2 + 3)
print(5 - (2 + 3))
print(2 ** 3 ** 2)