from email.policy import default
import sys
from datetime import datetime
from tabulate import tabulate


def next_id(transaction):
    return max((t["Id"]for t in transaction),default=0)+1

# def income_id():
#     income_id.calls += 1
#     return income_id.calls

# def expense_id():
#     expense_id.calls += 1
#     return expense_id.calls

# income_id.calls=0
# expense_id.calls=0

def add_income(Income):
    try:
        income=float(input("\nEnter your income : "))
        if income<0:
            print("\nCan't insert negative values!!")
            return
    except ValueError:
        print("\nPlease enter digits only!!")
    else:
        category=input("\nEnter type of income : ")
        user_date = input("\nEnter date (YYYY-MM-DD): ")
        try:
            income_date = datetime.strptime(user_date, "%Y-%m-%d").date()
        except ValueError:
            print("\nInvalid date!")
        else:

            Transactions={
                "Id":next_id(Income),
                "Type":category,
                "Amount":income,
                "Kind": "Income",
                "Date":income_date
            }
            Income.append(Transactions)
            print("\nIncome details successfully added!")

def add_expense(Expense):
    available_expenses=["Food","Accomodation","Entertainment","Utilities","Transportation","Healthcare","Others"]
    expense_des=input("\nChoose the Expense :\n-Food\n-Accomodation\n-Entertainment\n-Utilities\n-Transportation\n-Healthcare\n-Others\n : ").lower().capitalize()
    if not expense_des in available_expenses:
        print("\nPlease choose from the following expense only") 
        return
    else:
        try:
            amount=float(input("\nEnter the Expense amount : "))
            if amount<0:
                print("\nCan't insert negative values!!")
                return
        except ValueError:
            print("\nPlease enter correct values only!!")
        else:
            user_date = input("\nEnter date (YYYY-MM-DD): ")
            try:
                    expense_date = datetime.strptime(user_date, "%Y-%m-%d").date()
            except ValueError:
                    print("\nInvalid date!")
            else:
                expense={
                    "Id":next_id(Expense),
                    "Type":expense_des,
                    "Amount":amount,
                    "Kind":"Expense",
                    "Date":expense_date
                }
                Expense.append(expense)
                print("\nExpense successfully added!")


def calc_balance(Transaction):
    balance=sum(t["Amount"] for t in Transaction if t["Kind"]=="Income")
    expenses=sum(t["Amount"] for t in Transaction if t["Kind"]=="Expense")
    total_balance=balance-expenses
    return balance,expenses,total_balance


def view_balance(Transaction):
    if not Transaction:
        print("\nNo transaction found!!")
        return
    balance,expenses,total_balance=calc_balance(Transaction)
    table = [
        {"Id": t["Id"], "Date":t["Date"], "Type": t["Type"],"Kind": t["Kind"], "Amount(Rs)": t["Amount"]}
        for t in Transaction
    ]
    print(tabulate(table, headers="keys"))
    print(f"\nTotal Income{"":>30}Rs{balance:,.2f}")
    print(f"\nTotal Expenses{"":>28}Rs{expenses:,.2f}")
    print(f"\nTotal Balance{"":>29}Rs{total_balance:,.2f}")
def show_summary():
    ...
    

def show_monthly_record():
    ...

def delete_transaction():
    ...

def main():
    Transaction=[]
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
                        add_income(Transaction)
                    case 2:
                        add_expense(Transaction)
                    case 3:
                        view_balance(Transaction)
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