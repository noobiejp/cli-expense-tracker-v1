expenses = []
#    adding expense function
def add_expense():
    amount = float(input("Enter expense amount"))
    expenses.append(amount)
    print("Expenses added successfully!")

def show_total():
    total = 0
    for expense in expenses:
        total = total + expense
    print("Total expense",total)

def show_expenses():
    print("Expenses list:")
    for expense in expenses:
        print(expense)

while true:
    print("\n---Expense Tracker Menu---")
    print("1. Add Expense")
    print("2. Show Total")
    print("3. Show Expenses")
    print("4. Exit")
    

    choice = input("Enter your choice:")

    if choice == "1":
       add_expense()
    elif choice == "2":
       show_total()
    elif choice == "3":
       show_expenses()
    elif choice =="4":
       print("Goodbye")
       break
    else:
       print("Invalid choice")
    

