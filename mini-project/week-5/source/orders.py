import time, string
from utils import clear, orders, check_num

#global variables
status = ["preparing", "waiting for delivery", "out-for-delivery", "completed"]

# loops over list of dictionaries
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
        "status": "preparing",
        "items": ""
}
    name = input("Name? ").title()
    address = input("Address? ").title()
    phone = input("Phone Number? (must be a registered UK number) ").title()

    phone = check_num(phone) # runs number through format checker

    #load_prod()
    #print(f' {idx} {products})
    #chosen_index = input("what products do you want? ")
    
    #load_cour()
    #print(f' {idx} {couriers})
    #chosen_index = input("what courier do you want to use? ")

    #add to new_dict

    new_dict["customer_name"] = name
    new_dict["customer_address"] = address
    new_dict["customer_phone"] = phone
    new_dict["time_ordered"] = time.ctime()
    orders.append(new_dict)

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
    
    # add courier and products indexes on order dictionary

def delete_order():
    view_order()
    user_input = int(input("Which index do you want to delete? "))
    del orders[user_input-1]
    clear()
    print("The order has been succesfully deleted\n")
