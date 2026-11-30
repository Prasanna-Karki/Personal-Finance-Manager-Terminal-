import sys
from datetime import datetime



def income_id():
    income_id.calls += 1
    return income_id.calls

def expense_id():
    expense_id.calls += 1
    return expense_id.calls

income_id.calls=0
expense_id.calls=0

def add_income(Income):
    try:
        income=int(input("\nEnter your income : "))
        category=input("\nEnter type of income : ")
        description=input("\nEnter Description : ")
    except ValueError:
        print("Please enter integers only!!")
    else:
        user_date = input("Enter date (YYYY-MM-DD): ")
        try:
            income_date = datetime.strptime(user_date, "%Y-%m-%d").date()
        except ValueError:
            print("Invalid date!")
        else:

            Transactions={
                "Id":income_id(),
                "Type":category,
                "Amount":income,
                "Description":description,
                "Date":income_date
            }
            Income.append(Transactions)
            print("Income details successfully added!")

def add_expense(Expense):
    available_expenses=["Food","Accomodation","Entertainment","Utilities","Transportation","Healthcare","Other"]
    expense_des=input("\nChoose the Expense :\n-Food\n-Accomodation\n-Entertainment\n-Utilities\n-Transportation\n-Healthcare\n-Other\n : ").lower().capitalize()
    if not expense_des in available_expenses:
        print("Please choose from the following expense only") 
        return
    else:
        try:
            amount=int(input("\nEnter the Expense amount : "))
            description=input("\nEnter Description : ")
        except ValueError:
            print("Please enter correct values only!!")
        else:
            user_date = input("Enter date (YYYY-MM-DD): ")
            try:
                    expense_date = datetime.strptime(user_date, "%Y-%m-%d").date()
            except ValueError:
                    print("Invalid date!")
            else:
                expense={
                    "Id":expense_id(),   
                    "Type":expense_des,
                    "Amount":amount,
                    "Description":description,
                    "Date":expense_date
                }
                Expense.append(expense)
                print("\nExpense successfully added!")

def add_Expenditure():
    ...

def view_balance(Transaction,Expense):
    for transaction in Transaction:
        print(transaction)

    for expense in Expense:
        print(expense)
    

def show_summary():
    ...

def show_monthly_record():
    ...

def delete_transcation():
    ...

def main():
    Transaction=[]
    Income=[]
    Expense=[]
    while True:
        print("\n\n================================================" \
        "\n" \
        "      Welcome to Personal Finanace Manager"
        "\n" \
        "================================================"
        "\n" \
        "1. Add Income" \
        "\n" \
        "2. Add Expense" \
        "\n" \
        "3. View Balance" \
        "\n" \
        "4. Expense Summary" \
        "\n" \
        "5. Monthly Record" \
        "\n" \
        "6. Delete Transaction" \
        "\n" \
        "7. Exit")
        try:
            user_choice=int(input("\nChose an option : "))
        except ValueError:
            print("Please type integers only !!")
        else:     
            match user_choice:
                    case 1:
                        add_income(Income)
                    case 2:
                        add_expense(Expense)
                    case 3:
                        view_balance(Transaction,Expense)
                    case 4:
                        ...
                    case 5:
                        ...
                    case 6:
                        ...
                    case 7:
                        sys.exit(0)
                    case _:
                        print("Please enter numbers 1-7 only !!")


if __name__=="__main__":
    main()