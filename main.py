import json
import random
import string
from pathlib import Path


class Loan:
    database = "loan_data.json"
    data = []

    try:
        if Path(database).exists():
            with open(database, "r") as fs:
                data = json.load(fs)
        else:
            data = []
    except Exception as err:
        print(f"Error loading database: {err}")
        data = []

    @classmethod
    def __update(cls):
        with open(cls.database, "w") as fs:
            json.dump(cls.data, fs, indent=4)

    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_uppercase, k=3)
        num = random.choices(string.digits, k=5)
        acc = alpha + num
        random.shuffle(acc)
        return "".join(acc)

    def create_account(self):

        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        email = input("Enter Email: ")
        pin = input("Create 4-digit PIN: ")

        if age < 18:
            print("Applicant must be 18+ years old.")
            return

        if len(pin) != 4 or not pin.isdigit():
            print("PIN must be exactly 4 digits.")
            return

        loan_amount = float(input("Enter Loan Amount: "))
        interest_rate = float(input("Enter Interest Rate (%): "))

        account = {
            "account_no": Loan.__accountgenerate(),
            "name": name,
            "age": age,
            "email": email,
            "pin": pin,
            "loan_amount": loan_amount,
            "interest_rate": interest_rate,
            "remaining_loan": loan_amount,
            "status": "Active"
        }

        Loan.data.append(account)
        Loan.__update()

        print("\nLoan Account Created Successfully!")
        print(f"Account Number: {account['account_no']}")

    def search_account(self):
        acc_no = input("Enter Account Number: ")

        for account in Loan.data:
            if account["account_no"] == acc_no:
                for key, value in account.items():
                    print(f"{key}: {value}")
                return account

        print("Account not found.")
        return None

    def view_all_accounts(self):
        if not Loan.data:
            print("No accounts available.")
            return

        for account in Loan.data:
            print("-" * 40)
            print(f"Account No : {account['account_no']}")
            print(f"Name       : {account['name']}")
            print(f"Loan Amt   : {account['loan_amount']}")
            print(f"Remaining  : {account['remaining_loan']}")
            print(f"Status     : {account['status']}")

    def update_details(self):
        acc_no = input("Enter Account Number: ")

        for account in Loan.data:
            if account["account_no"] == acc_no:

                print("\nLeave blank if no change.")

                name = input("New Name: ")
                email = input("New Email: ")

                if name:
                    account["name"] = name

                if email:
                    account["email"] = email

                Loan.__update()
                print("Details Updated Successfully.")
                return

        print("Account not found.")

    def calculate_interest(self):
        acc_no = input("Enter Account Number: ")

        for account in Loan.data:
            if account["account_no"] == acc_no:

                years = float(input("Enter Loan Duration (Years): "))

                principal = account["remaining_loan"]
                rate = account["interest_rate"]

                interest = (principal * rate * years) / 100
                total = principal + interest

                print("\n LOAN Details")
                print(f"Principal Amount : {principal}")
                print(f"Interest Amount  : {interest}")
                print(f"Total Payable    : {total}")
                return

        print("Account not found.")

    def pay_emi(self):
        acc_no = input("Enter Account Number: ")
        pin = input("Enter PIN: ")

        for account in Loan.data:
            if account["account_no"] == acc_no:

                if account["pin"] != pin:
                    print("Incorrect PIN.")
                    return

                print(f"Remaining Loan: {account['remaining_loan']}")

                amount = float(input("Enter EMI Amount: "))

                if amount <= 0:
                    print("Invalid amount.")
                    return

                if amount > account["remaining_loan"]:
                    print("Amount exceeds remaining loan.")
                    return

                account["remaining_loan"] -= amount

                if account["remaining_loan"] == 0:
                    account["status"] = "Closed"

                Loan.__update()

                print("Payment Successful.")
                print("Remaining Loan:", account["remaining_loan"])
                return

        print("Account not found.")

    def close_loan(self):
        acc_no = input("Enter Account Number: ")

        for account in Loan.data:
            if account["account_no"] == acc_no:

                if account["remaining_loan"] == 0:
                    account["status"] = "Closed"
                    Loan.__update()
                    print("Loan Closed Successfully.")
                else:
                    print(
                        f"Remaining loan amount is {account['remaining_loan']}. Pay it first."
                    )
                return

        print("Account not found.")

    def delete_account(self):
        acc_no = input("Enter Account Number: ")

        for account in Loan.data:
            if account["account_no"] == acc_no:

                Loan.data.remove(account)
                Loan.__update()

                print("Account Deleted Successfully.")
                return

        print("Account not found.")


loan = Loan()

while True:
    print("\n")
    print("=" * 50)
    print("        LOAN MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Create Loan Account")
    print("2. Search Account")
    print("3. View All Accounts")
    print("4. Update Details")
    print("5. Calculate Interest")
    print("6. Pay EMI")
    print("7. Close Loan")
    print("8. Delete Account")
    print("9. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        loan.create_account()

    elif choice == "2":
        loan.search_account()

    elif choice == "3":
        loan.view_all_accounts()

    elif choice == "4":
        loan.update_details()

    elif choice == "5":
        loan.calculate_interest()

    elif choice == "6":
        loan.pay_emi()

    elif choice == "7":
        loan.close_loan()

    elif choice == "8":
        loan.delete_account()

    elif choice == "9":
        print("Thank You For Using Loan Management System")
        break

    else:
        print("Invalid Choice.")

