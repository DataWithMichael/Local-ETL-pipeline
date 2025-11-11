import os, json, csv
from pathlib import Path

# built in function to build path - without using os specific syntax
products = []
couriers = []
orders = []
products_file = Path("..") / "data" / "products.csv"
couriers_file = Path("..") / "data" / "couriers.csv"
orders_file = Path("..") / "data" / "orders.json"

# clears terminal - any os
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

#error handling functions
def empty_basket():
    if len(products) == 0:
        print("You have no products in your basket!\n")

def empty_couriers():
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

# retrieving data functions
def get_courier():
    try:
        with open(couriers_file) as file:
            read = csv.DictReader(file)
            for courier in read:
                couriers.append(courier)
    except FileNotFoundError as whoops:
        print(f"File not found: {whoops}")
    except Exception as whoops:
        print(f"An error occurred: {whoops}")

def get_orders():
    try :
        with open(orders_file, "r") as json_file:
            orders_data = json.load(json_file)
            orders.extend(orders_data) # extend used instead of append to assign data from Json
    except FileNotFoundError as whoops:
        print(f"File not found: {whoops}")
    except Exception as whoops:
        print(f"An error occurred: {whoops}")

# saving data functions
def save_courier():
    try:
        with open(couriers_file, "w") as file:
            keys = ["name", "phone"]
            writer = csv.DictWriter(file, keys)
            writer.writeheader()

            for courier in couriers:
                writer.writerow({"name": courier["name"], "phone": courier["phone"]})
                
    except FileNotFoundError as whoops:
        print(f"File not found: {whoops}")
    except Exception as whoops:
        print(f"An error occurred: {whoops}")

def save_orders():
    try :
        with open(orders_file, "w") as json_file:
           json.dump(orders, json_file, indent=4)
    except FileNotFoundError as whoops:
        print(f"File not found: {whoops}")
    except Exception as whoops:
        print(f"An error occurred: {whoops}")

# Potential to use JSON for orders data

# def get_orders():
#     with open("C:\\Users\\micha\\OneDrive\\Documents\\Python - GenDE\\mikes-portfolio\\mini-project\\week-4\\data\\orders.json") as file:
#         read_order = json.load(file)
