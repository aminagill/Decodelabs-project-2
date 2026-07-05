# this creates an empty list
expenses = []
# this creates currunt total like 0
total = 0
# Keep showing the menu until the user exits
while True:
     print("1. Add Expense")
     print("2. View Expenses")
     print("3. View Total")
     print("4. Delete Expense")
     print("5. Statistics")
     print("6. Exit")
     # Get users menu choice 
     choice = input("Choose an Option: ")
     # Add a new Expense
     if choice == ("1"):
         # Get expense details for the user 
         expense_name = input("Enter Expense Name")
         expense_amount = float(input("Enter amount: "))
         # Store one expense as a dictionary
         expense = {
         "name": expense_name,
         "amount": expense_amount
         }
         # Save expense in a list
         expenses.append(expense)
         # Update running total
         total = total + expense_amount
         print("Expense added Successfully")
     # Display all the saved expense
     elif choice == ("2"):
         if len(expenses) == 0:
            print("No expenses found.")
         else:
             # Print every expense with its number
             for index, expense in enumerate(expenses, start=1):
               print(f"{index}. {expense['name']} - Rs.{expense['amount']}")
     # Show total expense used 
     elif choice == "3":
         print(f"Total Spent: Rs.{total}")
     # Remove an expense by its name 
     elif choice == "4":
         # Make sure the list is not empty
         if len(expenses) == 0:
             print("No expense Deleted")
         else:
              # Ask which expense to delete 
              delete_name = input("Enter Expense Name to Delete")
              found = False
              # Search for matching expense
              for expense in expenses:
                 if expense['name'].lower() == delete_name.lower():
                    # Update the total after deleting 
                    total = total - expense["amount"]
                    expenses.remove(expense)
                    print("Expense Deleted")
                    found = True 
                    break
              # Show a message if nothing matched
              if found == False:
                 print("Expense not found")
     # Show expense summary 
     elif choice == "5":
         # Check if there are any expense
         if len(expenses) == 0:
             print("No Expense Found")
         else:
          # Find Highest expense
          highest = max(expenses, key=lambda x: x['amount'])
          # Find Lowest expense
         lowest = min(expenses, key=lambda x: x['amount'])
         # Find average expense
         average = total / len(expenses)
         print("statistic")
         print(f"Total Expenses : {len(expenses)}")
         print(f"total spent : Rs.{total}")
         print(f"highest Expense : {highest ['name']} - Rs.{highest['amount']}")
         print(f"lowest Expense : {lowest ['name']} - Rs.{lowest['amount']}")
         print(f"Average Expense: Rs.{average:.2f}")

     elif choice == "6":
           print("Thankyou for using Expense Tracker")
           break
     else:
         print("Invalid Option.")