balance = 1750

food = int(input("How much did you spend on food? "))
transport = int(input("How much did you spend on transport? "))
other = int(input("Any other spending? "))

total_spent = food + transport + other

remaining = balance - total_spent

print("\n------ DAILY REPORT ------")
print("Starting Balance:", balance)
print("Total Spent:", total_spent)
print("Remaining Balance:", remaining)