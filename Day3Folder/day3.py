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
name = input("Name: ")
pens = str(input("No. of pens: "))

print(name, "bought "+ pens, "pens" )

########################################################################
# Task 3:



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
for i in range(5):
    input(item)

shopping_list = []

for i in range(5):
    item = input("Enter item name: ")
    price = float(input("Enter item price: $"))

    shopping_list.append((item, price))

print("\nShopping List:")

for item, price in shopping_list:
    print(f"{item} = ${price:.2f}")

