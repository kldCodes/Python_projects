expenses={}
print("\n----------Expense Tracker---------")
while True:
    print("\n1.Add Expense")
    print("2.View Expenses")
    print("3.Show Total")
    print("4.Exit\n")
    try:
        choice=int(input("Enter your choice : "))
    except ValueError:
        print("Please enter a valid number!")
        continue
    if choice==1:
        category=input("Enter category : ")
        try:
            amount=int(input("Enter amount : "))
        except ValueError:
            print("Please enetr a valid number.")
            continue
        expenses[category]=expenses.get(category,0)+amount
        print("\nExpense added successfully.")
    elif choice==2:
        if not expenses:
            print("No expenses found.")
        else:
            print("Category ----> Amount")
            print("-"*25)
            for category,amount in expenses.items():
                print(f"{category}\t\t{amount}")
    elif choice==3:
        total_amount=sum(expenses.values())
        print("Total Amount = ",total_amount)
    elif choice==4:
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice!\nPlease enter a valid choice.")
    
