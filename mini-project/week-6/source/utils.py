import os
from db_connect import load_prod, load_cour

# clears terminal - any os
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

#error handling functions
def empty_basket(products):

    if len(products) == 0:
        print("You have no products in your basket!\n")

def empty_couriers(couriers):

    if len(couriers) == 0:
        print("You have no couriers in your list!\n")

# check if phone number format is correct
def check_num(phone):
    while True: # UK numbers always start with 07, 02 or 01 and are 11 digits long
        prefix = phone[0:2]
        if phone.isdigit() and len(phone) == 11 and (prefix == "07" or prefix == "02" or prefix == "01"):
            return phone
        else:
            print("This is not a valid UK phone number")
            phone = input("Enter a valid 11-digit UK phone number: ")
