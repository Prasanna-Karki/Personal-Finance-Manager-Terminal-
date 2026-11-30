import sys
from datetime import datetime

def add_income(Transaction):
    try:
        income=int(input("\nEnter your income : "))
        category=input("\nEnter type of income : ")
        description=input("\nEnter Description : ")
    except ValueError:
        print("Please enter integers only!!")
    else:
        user_date = input("Enter date (YYYY-MM-DD): ")
        try:
            date = datetime.strptime(user_date, "%Y-%m-%d").date()
        except ValueError:
                print("Invalid date!")
        else:
            Transactions={
                "Income":income,
                "Category":category,
                "Description":description,
                "Date":date
            }
            Transaction.append(Transactions)
            print("Income details successfully added!")

def add_expense():
    ...

def add_Expenditure():
    ...

def view_balance(Transaction):
    for tran in Transaction:
        print(tran)
    

def show_summary():
    ...

def show_monthly_record():
    ...

def delete_transcation():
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
        "3. Add Expenditure" \
        "\n" \
        "4. View Balance" \
        "\n" \
        "5. Expense Summary" \
        "\n" \
        "6. Monthly Record" \
        "\n" \
        "7. Delete Transaction" \
        "\n" \
        "8. Exit")
        try:
            user_choice=int(input("\nChose an option : "))
        except ValueError:
            print("Please type integers only !!")
        else:     
            match user_choice:
                    case 1:
                        add_income(Transaction)
                    case 2:
                        ...
                    case 3:
                        ...
                    case 4:
                        view_balance(Transaction)
                    case 5:
                        ...
                    case 6:
                        ...
                    case 7:
                        ...
                    case 8:
                        sys.exit(0)
                    case _:
                        print("Please enter numbers 1-8 only !!")


if __name__=="__main__":
    main()