# COMP-1327 Assignment 2 

## Description

This project is my second project in the COMP-1327 course. 
The program helps customers choose a PRF chequing account and calucaltes the monthly fee.


## Author

Mahakdeep Ghogha 

## Inputs

age 

Are you a student? (y/n) 

How many of debit transsctions each moonth?

Do you use Non-PRF bank machines? (y/n)

Do you send e-transfers? (y/n)

What is your typical closing balance per month?

## Outputs 

Recommend account: [Account type] account
Monthly fee:

## Test Cases

## 1. Basic Account 

- Age: 22
- Student: y 
- Debit transactions: 5
- Non-PRF ABMs: n
- e-Transfers: n 
- Balance: 1000

Expected: 1.98

Actual: 1.98

## 2. Basic Account senior fee wived 

- Age: 65
- Debit transactions: 10 
- Non-PRF ABMs: n
- e-transfers: n
- Balance: 500

Expected: 0.00

Actual: 0.00 

## 3. Basic Plus Account 

- Age: 30 
- Student: n
- Debit transactions: 20 
- Non-PRF ABMs: n 
- e-Transfers: n 
- Balance: 2000

Expected:: 11.95

Actual: 11.95

## 4. Preferred Account 

- Age: 25 
- Student: n 
- Debit transactions: 26 
- Non-PRF ABMs: n
- e-Transfers: n 
- Balance: 2000

Expected: 16.95

Actual: 16.95

## 5. Ultimate Account

- Age: 30 
- Student: n
- Debit Transactions: 26 
- Non-PRF ABMs: y
- e-Transfers: n 
- Balance: 3500

Expected: 30.95

Actual: 30.95

## 6. Ultimate Account + Student Discount 

- Age: 30 
- Student: y 
- Debit transactions: 26 
- Non-PRF ABMs: n 
- e-Transfers: y 
- Balance: 2000

Expected: 15.48 

Actual: 15.47

## 7. Ultimate Account + Balance waived 

- Age: 65 
- Debit transactions: 26 
- Non-PRF ABMs: n 
- Balance: 6500

Expected: 0.00 

Actual: 0.00








