# Write all your codes for Day 3 here.
# COMMENT out the previous task before going on to the next task
# print("hello from day3")

########################################################################
# Task 1:
# name = input("What is your name? ")
# title = input("What is your title? ")
# command = input("What is your command? ")

# print(title, name + " commands the peasants to " + command)

########################################################################
# Task 2:
# name = input("Name: ")
# pens = str(input("No. of pens: "))

# print(name, "bought "+ pens, "pens" )

########################################################################
# Task 3:
# num1 = int(input("Number 1: "))
# num2 = int(input("Number 2: "))

# print(num1 + num2)
# print(num1 - num2)
# print(num1 * num2)
# print (float(num1/num2))
########################################################################
# Task 4:



########################################################################
# Task 5:



########################################################################
# Task 6:



########################################################################
# Task 7:



########################################################################
# Task 8:



########################################################################
# Additional exercises:
# shopping_list = []

# for i in range(5):
#     item = input("Enter item name: ")
#     price = input("Enter price: ")
#     print(item + ": $" + str(price))

num1 = int(input("Number 1: "))
num2 = int(input("Number 2: "))

operation = input("Choose an operation (+, -, *, /): ")

if operation == "+":
    print(num1 + num2)

elif operation == "-":
    print(num1 - num2)

elif operation == "*":
    print(num1 * num2)

elif operation == "/":
    print(float(num1 / num2))

else:
    print("Invalid operation!")
