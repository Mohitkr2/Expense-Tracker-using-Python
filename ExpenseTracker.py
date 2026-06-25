#Expense Tracker

expenses = [] #List of expenses in form of dictionaries

print("Welcome to the Expense Tracker")

while True:
    print("====MENU====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Kharcha")
    print("4. Exit")

    choice = int(input("Enter your choice : "))

    #Add Expense
    if choice == 1:
        date = input("Enter date (YYYY-MM-DD): ")
        category = input("Enter category (e.g., Food, Transport, Entertainment etc.): ")
        description = input("Description of Expense : ")
        amount = float(input("Enter the amount : "))
        
        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenses.append(expense)
        print("\n Expense added successfully.")

    #View All Expenses
    elif choice == 2:
        if(len(expenses) ==0 ):
            print("Nothing Spend till now.")
        else:
            print("===== Your all expenses =====")
            count = 1
            for eachSpent in expenses:
                print(f"Spent No.{count} : {eachSpent["date"]}, {eachSpent["category"]}, {eachSpent["description"]}, {eachSpent["amount"]}")
                count += 1

    #View Total Spending
    elif choice == 3:
        total = 0
        for eachSpent in expenses:
            total = total + eachSpent["amount"]
        
        print("\n  Total Expense = ", total)

    #Exit
    elif choice == 4:
        print("Thanks for using our system.")
        break 


    else:
        print("INVALID CHOICE. TRY AGAIN!!")