"""
Assignment: 2 
File: ghogha_M_assignment_2.py
Description:
This program helps customers choose a PRF chequing account and calculates the monthly fee.
"""

_author_ = "Mahakdeep Ghogha"
_version_ = "1.0.0"

# Step 1: Ask Customer Questions 

# Ask for age 
age = int(input("Enter your age:"))

# Ask if the customer is a student (only if age < 60)
is_student = "n" # default
if age < 60:
    is_student = input("Are you a student? (y/n): ").strip().lower()

#Ask how many debit transactions per month
debit_transactions = int(input("How many debit transctions each month? "))

#Ask if customer uses other bank machines (non-PRF ABMs)
use_other_abm = input("Do you use-PRF bank machines? (y/n): ").strip().lower()

#Ask if the customer sends e-Transfers
user_etransfer = input("Do you send e-Transfers? (y/n): ").strip().lower()

#Ask Amount of money the customer typically has in their account per month (closing balance)
closing_balance = float(input("What is your typical closing balance per month? "))

# Step 2: Determine Account Type 

account_type  = ""

if debit_transactions <= 12:
    account_type = "Basic"
elif debit_transactions <= 25:
    account_type = "Basic Plus"
else:
    # More than 25 transaction: preferred or Ultimate 
    if use_other_abm == "y" or user_etransfer == "y":
        account_type = "Ultimate"
    else:
        account_type = "Preferred"

# Output
print(f"Recommened account: {account_type} Account")

# Step 3: Determine the Monthly Fee

# Define base fees and minimum balances
account_fees = {
    "Basic": {"fee": 3.95, "min_balance": None},
    "Basic Plus": {"fee": 11.95, "min_balance": 3000},
    "Preferred": {"fee": 16.95, "min_balance": 4000},
    "Ultimate": {"fee": 30.95, "min_balance": 6000},
}

monthly_fee = account_fees[account_type]["fee"]
min_balance = account_fees[account_type]["min_balance"]

# 1: Waive fee if balance meets minimum
if min_balance is not None and closing_balance >= min_balance:
    monthly_fee = 0.00
else:
    # 2: Senior (age 60+)
    if age >= 60:
        if account_type == "Basic":
            monthly_fee = 0.00
        else:
            monthly_fee = round(monthly_fee * 0.70, 2) #30% discount
    # 3: Students
    elif is_student == "y":
        monthly_fee = round(monthly_fee * 0.50, 2) #50% discount

# Print account and monthly fee 
print(f"Recommended account: {account_type} Account")
print(f"Monthly fee: ${monthly_fee:.2f}")
    