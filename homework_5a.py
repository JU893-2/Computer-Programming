# Um, Jongwon
# Comptuer Programming, period 4
# Assignment: Homework 6
# Nov 12

# Input Statements 
# 1 Restaurant Seating

ask=int(input("How many people are in the dinner group. Please enter a valid number. No negatives, zero, or decimals"))
if ask <8 and ask >=1:
    print("We have a table for you")
    if ask <=0:
        print("What do you mean")

else: 
    print("You will have to wait")

# 2 Multiples of Ten
num = float(input("Enter a number: "))
if num <= 0 or num % 1 != 0:
    print("That number does not make sense.")
elif num % 10 == 0:
    print("The number is a multiple of 10.")
else:
    print("The number is not a multiple of 10.")

# While loops
# 3 Pizza Toppings
topping = ""
while topping != 'quit':
    topping = input("Enter a pizza topping (or 'quit' to exit): ")
    if topping != 'quit':
        print(f"Adding {topping} to your pizza.")

# 4 Movie Tickets
active = True
while active:
    age = input("Enter your age (or 'quit' to exit). Please enter a valid number. No negatives, zero, or decimals: ")
    if age == 'quit':
        active = False
        break
    age = int(age)
    if age < 3 and age >= 1:
        print("Your ticket is free")
    elif age >= 3 and age <= 12:
        print("Your ticket is $10")
    elif age > 12:
        print("Your ticket is $15")
    else:
        print("What do you mean")

# 5 Deli 
sandwich_orders = ['tuna', 'turkey', 'ham', 'club']
finished_sandwiches = []

while sandwich_orders:
    current_sandwich = sandwich_orders.pop(0)
    print(f"I made your {current_sandwich} sandwich.")
    finished_sandwiches.append(current_sandwich)

print("Finished sandwiches:")
for sandwich in finished_sandwiches:
    print(sandwich)
# 6 No Pastrami
sandwich_orders = ['pastrami', 'tuna', 'pastrami', 'turkey', 'pastrami', 'ham']
finished_sandwiches = []

print("The deli has run out of pastrami.")

while 'pastrami' in sandwich_orders:
    sandwich_orders.remove('pastrami')

while sandwich_orders:
    current_sandwich = sandwich_orders.pop(0)
    print(f"I made your {current_sandwich} sandwich.")
    finished_sandwiches.append(current_sandwich)

print("Finished sandwiches:")
for sandwich in finished_sandwiches:
    print(sandwich)
# 7 Dream Vacation
responses = {}
name = input("What is your name? ")
place = input("If you could visit one place in the world, where would you go? ")
responses[name] = place

print("Vacation Poll Results")
for name, place in responses.items():
    print(f"{name} would like to visit {place}.")








    
