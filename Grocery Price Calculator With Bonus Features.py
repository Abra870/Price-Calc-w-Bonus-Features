'''COSC 1315 – Introduction to Computer Programming
Week 13
11-28-2025
Desc:
This project is a functioning Grocery Price Calculator (With 5 bonus features). 
It is meant to calculate a receipt using the option to select items, enter quantities, and produce a final total.'''

import datetime
import random

# 1. Here we input the item name
item = input("Item: ")

# 2. Here we input how many were purchased
quantity = int(input("Quantity: "))

# 3. Here we input the price of one item
price = float(input("Price per item: $"))

# ---- Bonues Features Added ----

# Subtotal before tax/tip 
subtotal = quantity * price

# Tax-exempt feature
exempt = input("Tax exempt (y/n): ")
tax = 0 if exempt.lower() == 'y' else subtotal * 0.0825

# Tip feature
tip = float(input("Enter tip amount: $"))

# Final total
total = subtotal + tax + tip

# Date/Time stamp feature
now = datetime.datetime.now()

# Random thank-you message list
msgs = ['Thanks!', 'Come again!', 'We appreciate you!']

# Receipt Printing Function

def print_receipt():
    print("\nFinal Receipt:")
    print("-----------------------")
    print("Date/Time:", now.strftime('%m-%d-%Y %I:%M %p'))
    print(f"{item} x {quantity} = ${subtotal:.2f}")
    print(f"Tax: ${tax:.2f}")
    print(f"Tip added: ${tip:.2f}")
    print("-----------------------")
    print(f"TOTAL = ${total:.2f}")
    print(random.choice(msgs))
    print("-----------------------\n")

# Reprint feature 

while True:
    print_receipt()
    again = input("Print again? (y/n): ")
    if again.lower() != 'y':
        break
