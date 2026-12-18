
# Expense Tracker
# Project 2 - DecodeLabs

print("=" * 40)
print("        WELCOME TO EXPENSE TRACKER")
print("=" * 40)

# Initialize total outside the loop
total = 0
count = 0

print("\nEnter your expenses one by one.")
print("Type 'quit' to finish.\n")

# Continuous expense entry
while True:
    user_input = input("Enter expense amount: ")

    # Exit condition
    if user_input.lower() == "quit":
        break

    # Validate and process input
    try:
        expense = int(user_input)

        if expense < 0:
            print("Invalid amount! Enter a positive value.\n")
            continue

        # Accumulator pattern
        total += expense
        count += 1

        print(f"Expense added: Rs. {expense}")
        print(f"Current Total: Rs. {total}\n")

    except ValueError:
        print("Invalid input! Please enter a number.\n")

# Final output
print("\n" + "=" * 40)
print("           EXPENSE SUMMARY")
print("=" * 40)
print(f"Total Expenses Entered: {count}")
print(f"Total Spent: Rs. {total}")
print("=" * 40)
print("Thank you for using Expense Tracker!")