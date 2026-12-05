import sys
from datetime import datetime
from tabulate import tabulate
import csv
import os

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Data.csv")

def next_id(transaction):
    return max((t["Id"]for t in transaction),default=0)+1

def check_date(value,date):

    return value["Date"].year==date.year and value["Date"].month==date.month


def calc_balance(Transaction):
    #'balance' stores total sum of income and 'expenses' stores the total expense 
    balance=sum(t["Amount"] for t in Transaction if t["Kind"]=="Income")
    expenses=sum(t["Amount"] for t in Transaction if t["Kind"]=="Expense")
    return balance,expenses,balance-expenses


def save_data(transactions):
    headers=["Id","Date","Category","Kind","Amount"]
    with open(DATA_FILE,"w",newline='') as csvwriter:
            csvwrite=csv.DictWriter(csvwriter,fieldnames=headers)
            csvwrite.writeheader()
            csvwrite.writerows(transactions)


#Income!!
def add_income(transaction):
    try:
        income=float(input("\nEnter your income : "))
        if income<=0:
            print("\nCan't insert negative values or only Zeros!!")
            return
    except ValueError:
        print("\nPlease enter digits only!!")
    else:
        category=input("\nEnter type of income : ").capitalize()
        user_date = input("\nEnter date (YYYY-MM-DD): ")
        try:
            # strp function allows the date to to store a date in a valid format that is relevant to format indicated in the statement
            income_date = datetime.strptime(user_date, "%Y-%m-%d").date()
        except ValueError:
            print("\nInvalid date!")
        else:

            Transactions={
                "Id":next_id(transaction),
                "Date":income_date,
                "Category":category,
                "Kind": "Income",
                "Amount":income
            }
            transaction.append(Transactions)
            print("\nIncome details successfully added!")
            save_data(transaction)

#Expensee!!
def add_expense(transaction):
    available_expenses=["Food","Accommodation","Entertainment","Utilities","Transportation","Healthcare","Others"]
    expense_des=input("\nChoose the Expense :\n-Food\n-Accommodation\n-Entertainment\n-Utilities\n-Transportation\n-Healthcare\n-Others\n : ").lower().capitalize()
    if not expense_des in available_expenses:
        print("\nPlease choose from the following expense only") 
        return
    else:
        try:
            amount=float(input("\nEnter the Expense amount : "))
            if amount<=0:
                print("\nCan't insert negative values or only Zeros!!")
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
                    "Id":next_id(transaction),
                    "Date":expense_date,
                    "Category":expense_des,
                    "Kind":"Expense",
                    "Amount":amount
                }
                transaction.append(expense)
                print("\nExpense successfully added!")
                save_data(transaction)

#Deletion!!
def delete_transaction(transaction,id):
    if id not in [t["Id"] for t in transaction]:
        print("\nThere is no such ID available in the list!!")
    else:

        transaction.remove(
                next(t for t in transaction if t["Id"]==id)
        )
        print(f"\nRecord with Id : {id} was successfully removed !! ")
        save_data(transaction)



#Shows record based yearly-monthy information
def show_yearly_monthly_record(transaction,date):
    if not transaction:
        print("\nNo record found!!")
        return
    
    table=[]
    for t in transaction:
        if check_date(t,date):
            table.append(t)

    if not table:
        print(f"\nNo records that match the date {date.year}-{date.month} was found in the list!!")
        return
    balance,expenses,total_balance=calc_balance(table)
    print(f"\nThe records from {date.year}-{date.month} are : \n")
    print(tabulate(table,headers="keys",tablefmt="rounded_grid"))
    print(f"\nTotal Income{'':>30}Rs {balance:,.2f}")
    print(f"\nTotal Expenses{'':>28}Rs {expenses:,.2f}")
    print(f"\nTotal Balance{'':>29}Rs {total_balance:,.2f}")


#Prints the details of all the records
def view_totalrecord(Transaction):
    if not Transaction:
        print("\nNo record found!!")
        return
    balance,expenses,total_balance=calc_balance(Transaction)
    # Here 'table' stores the values of respective keys from the transaction dictionary
    table = [
        {"Id": t["Id"], "Date":t["Date"], "Category": t["Category"],"Kind": t["Kind"], "Amount(Rs)": t["Amount"]}
        for t in Transaction
    ]
    print("\n"*3)
    # tabulate formats the data in tabular strucutre for better visualization
    print(tabulate(table, headers="keys",tablefmt="rounded_grid"))
    # '>' Represents left alignment and the digits after that represents the number of spaces to move on specified alignment
    print(f"\nTotal Income{'':>30}Rs {balance:,.2f}")
    print(f"\nTotal Expenses{'':>28}Rs {expenses:,.2f}")
    print(f"\nTotal Balance{'':>29}Rs {total_balance:,.2f}")

#Prints the expense summary of all total records
def show_summary(transaction):
    if not transaction:
        print("\nThere is no record yet!!")
        return
    table=[{
        "Category":t["Category"],
        "Amount(Rs)":t["Amount"]}
        for t in transaction if t["Kind"]=="Expense"
    ]
    if not table:
        print("\nNo expenses yet!!")
        return
    
    print(tabulate(table,headers="keys",tablefmt="rounded_grid"))
    expense_list=[]
    for t in table:
            if t["Category"] not in expense_list:
                expense_list.append(t["Category"])
    print(f"\nExpense Category{'':>27}Amount\n")
    for expense in expense_list:
        total=sum(
            t['Amount'] for t in transaction 
            if t['Category']==expense and t["Kind"]=="Expense")
        print(f"{expense:<20}{'':>20}Rs {total:,.2f}")
      

def main():
    try:
        with open(DATA_FILE,"r") as file:
            Transaction=[]
            for row in csv.DictReader(file):
                row["Id"]=int(row["Id"])
                row["Date"]=datetime.strptime(row["Date"],"%Y-%m-%d").date()
                row["Amount"]=float(row["Amount"])
                Transaction.append(row)
    except FileNotFoundError:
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
        "3. Delete Transaction" \
        "\n" \
        "4. Expense Summary" \
        "\n" \
        "5. Monthly Record" \
        "\n" \
        "6. View Total Record" \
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
                        try:
                            id=int(input("\nEnter the Id of the service you want to delete : "))
                        except ValueError:
                            print("\nPlease enter integers only!!")
                        else:
                            delete_transaction(Transaction,id)
                        
                    case 4:
                        show_summary(Transaction)

                    case 5:
                        user_date = input("\nEnter the Year&Month of transaction record you want to be displayed (YYYY-MM): ")
                        try:
                            date = datetime.strptime(user_date, "%Y-%m").date()
                        except ValueError:
                            print("\nInvalid date!")
                        else:
                            show_yearly_monthly_record(Transaction,date)

                    case 6:
                        view_totalrecord(Transaction)
                        
                    case 7:
                        sys.exit(0)

                    case _:
                        print("Please enter numbers 1-7 only !!")


if __name__=="__main__":
    main()