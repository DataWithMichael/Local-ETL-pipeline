import time, string
from utils import clear, orders

#global variables
status = ["preparing", "waiting for delivery", "out-for-delivery", "completed"]

# order1 = {
#         "customer_name": "Jon Jones",
#         "customer_address": "Main Street, LONDON",
#         "customer_phone": "07987654321",
#         "courier": 2,
#         "time_ordered": "Thu Jun 19 14:30:29 2025",
#         "status": "preparing"
# }
# order2 = {
#         "customer_name": "Tom Aspinall",
#         "customer_address": "High Street, Manchester",
#         "customer_phone": "02084598765",
#         "courier": 1,
#         "time_ordered": "Thu Jun 19 18:00:14 2025",
#         "status": "preparing"
# }

# orders = [order1, order2]

def view_order():
    idx = 0
    for x in orders:
        idx += 1
        print(f"--- ORDER {idx} ---")
        for key, value in x.items():
            print(f"{key}: {value}")
        print()
    print("\n")


def add_order():
    new_dict = {
        "customer_name": "",
        "customer_address": "",
        "customer_phone": "",
        "courier": "",
        "time_ordered": "",
        "status": "preparing"
}
    name = input("Name? ").title()
    address = input("Address? ").title()
    phone = input("Phone Number? (must be a registered UK number) ").title()

    phone = check_num(phone)

    new_dict["customer_name"] = name
    new_dict["customer_address"] = address
    new_dict["customer_phone"] = phone
    new_dict["time_ordered"] = time.ctime()
    orders.append(new_dict)

def check_num(phone):
    while True: # UK numbers always start with 07, 02 or 01 and are 11 digits long
        prefix = phone[0:2]
        if phone.isdigit() and len(phone) == 11 and (prefix == "07" or prefix == "02" or prefix == "01"):
            return phone
        else:
            print("This is not a valid UK phone number")
            phone = input("Enter a valid 11-digit UK phone number: ")

def order_status():
    view_order()
    user_input = int(input("Which index do you want to change the status of? "))
    idx = 0
    for x in status:
        idx += 1
        print(f" {idx} | {x}")
    print("\n")
    status_index = int(input("What would you like to change this status to? "))
    new_status = status[status_index-1]
    order = orders[user_input-1]
    order["status"] = new_status

def update_order():
    view_order()
    user_input = int(input("Which index do you want to update? "))
    order = orders[user_input-1]
    for key, value in order.items():
        if key == "courier":
            break
        new_value = input(f"{key} is currently set to {value}, what would you like to set it to? ").title()
        if new_value == "":
            continue
        elif key == "customer_phone":
            order["customer_phone"] = check_num(new_value) # checks if the phone_number is valid
            clear()
            break # then ends loop as we do not want to change "time" or "status"
        else:
            order[key] = new_value # must assign the new variable to the dict.KEYS, not the old values themselves
    #clear()

def delete_order():
    view_order()
    user_input = int(input("Which index do you want to delete? "))
    del orders[user_input-1]
    clear()
    print("The order has been succesfully deleted\n")
