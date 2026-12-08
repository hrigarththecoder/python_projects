
print("=" * 50)
print("       WELCOME TO YOUR PERSONAL EXPENSE TRACKER")
print("=" * 50)

expenses = {
    "Food": [],
    "Travel": [],
    "Shopping": [],
    "Education": [],
    "Entertainment": [],
    "Others": []
}

while True:
    print("\n" + "=" * 50)
    print("                  MAIN MENU")
    print("=" * 50)

    print("1. Add an expense")
    print("2. View all expenses")
    print("3. View category-wise expenses")
    print("4. View total expenditure")
    print("5. View highest spending category")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        print("\n--- ADD AN EXPENSE ---")

        for i in expenses:
            print("-", i)

        categ= input("\nEnter category: ").strip().title()

        if categ in expenses:
                amount = float(input("Enter amount (Rs.): "))

                if amount > 0:
                    expenses[categ].append(amount)
                    print("Expense added successfully!")
                else:
                    print("Enter a positive amount.")

           


    elif choice == "2":
        print("\n--- ALL EXPENSES ---")

        for i in expenses:
            print(i, ":", expenses[i])

    elif choice == "3":
        print("\n--- CATEGORY-WISE EXPENSES ---")
        print("-" * 35)
        print('Category'                             'Amount (Rs.)')
        print("-" * 35)

        for i in expenses:
            total = sum(expenses[i])
            print(i," - ",total)

        print("-" * 35)

    elif choice == "4":
        total = 0

        for i in expenses:
            total += sum(expenses[i])

        print("\n--- TOTAL EXPENDITURE ---")
        print(f"Total amount spent: Rs. {total}")

    elif choice == "5":
        highest = 0
        highest_category = "None"

        for i in expenses:
            total = sum(expenses[i])

            if total > highest:
                highest = total
                highest_category = i

        print("\n--- HIGHEST SPENDING CATEGORY ---")
        print("Category:", highest_category)
        print(f"Amount: Rs. {highest:.2f}")

    elif choice == "6":
        print("\n" + "=" * 50)
        print("       THANK YOU FOR USING EXPENSE TRACKER")
        print("          Spend wisely, save smartly!")
        print("=" * 50)
        break

    else:
        print("Invalid choice! Please try again.")
