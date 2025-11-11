import os, json

# #global variable
products = []
couriers = []
orders = []

def clear(): # clears terminal - any os
    os.system('cls' if os.name == 'nt' else 'clear')

#error handling function
def empty_basket():
    if len(products) == 0:
        print("You have no products in your basket!\n")

def empty_couriers():
    if len(couriers) == 0:
        print("You have no couriers in your list!\n")

def get_courier():
    try:
        with open("C:\\Users\\micha\\OneDrive\\Documents\\Python - GenDE\\mikes-portfolio\\mini-project\\week-3\\data\\couriers.txt") as file:
            read_list = file.readlines()
        for courier in read_list:
            trimmed_cour = courier.strip()
            couriers.append(trimmed_cour)
    except FileNotFoundError as whoops:
        print(f"File not found: {whoops}")
    except Exception as whoops:
        print(f"An error occurred: {whoops}")

def get_products():
    try:
        with open("C:\\Users\\micha\\OneDrive\\Documents\\Python - GenDE\\mikes-portfolio\\mini-project\\week-3\\data\\products.txt") as file:
            read_list = file.readlines()
        for product in read_list:
            trimmed_prod = product.strip()
            products.append(trimmed_prod)
    except FileNotFoundError as whoops:
        print(f"File not found: {whoops}")
    except Exception as whoops:
        print(f"An error occurred: {whoops}")

def get_orders():
    try :
        with open("C:\\Users\\micha\\OneDrive\\Documents\\Python - GenDE\\mikes-portfolio\\mini-project\\week-3\\data\\orders.json", "r") as json_file:
            orders_data = json.load(json_file)
            orders.extend(orders_data) # extend used instead of append to assign data from Json
    except FileNotFoundError as whoops:
        print(f"File not found: {whoops}")
    except Exception as whoops:
        print(f"An error occurred: {whoops}")

def save_courier():
    try:
        with open("C:\\Users\\micha\\OneDrive\\Documents\\Python - GenDE\\mikes-portfolio\\mini-project\\week-3\\data\\couriers.txt", "w") as file:
            for courier in couriers:
                file.write(f"{courier}\n")
    except FileNotFoundError as whoops:
        print(f"File not found: {whoops}")
    except Exception as whoops:
        print(f"An error occurred: {whoops}")

def save_products():
    try:
        with open("C:\\Users\\micha\\OneDrive\\Documents\\Python - GenDE\\mikes-portfolio\\mini-project\\week-3\\data\\products.txt", "w") as file:
            for product in products:
                file.write(f"{product}\n")
    except FileNotFoundError as whoops:
        print(f"File not found: {whoops}")
    except Exception as whoops:
        print(f"An error occurred: {whoops}")


# Potential to use JSON for orders data

# def get_orders():
#     with open("C:\\Users\\micha\\OneDrive\\Documents\\Python - GenDE\\mikes-portfolio\\mini-project\\week-3\\data\\orders.json") as file:
#         read_order = json.load(file)
