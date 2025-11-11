import time, string #.title() is used
from utils import clear, check_num
from db_connect import load_orders, save_order_to_db, load_order_status, update_order_to_db, delete_order_from_db
from products import view_prod
from couriers import view_cour

# loops over list of dictionaries
def view_order(orders):

    idx = 0
    for x in orders:
        idx += 1
        print(f"--- ORDER {idx} ---")
        for key, value in x.items():
            print(f"{key}: {value}")
        print()
    print("\n")

def add_order(products, couriers):
    new_dict = {
        "customer_name": "",
        "customer_address": "",
        "customer_phone": "",
        "courier": "",
        "time_ordered": "",
        "status": "1",
        "items": ""
}
    clear()
    name = input("Name? ").title()
    address = input("Address? ").title()
    phone = input("Phone Number? (must be a registered UK number) ").title()

    phone = check_num(phone) # runs number through format checker
    clear()

    view_prod(products)    
    chosen_prods = input("Please select the products you want to add to your order: (1 2 5) ")
    items = chosen_prods.replace(" ", ",")    

    clear()
    view_cour(couriers)
    chosen_cour = input("Please select the id of the courier you want to use: ")
  
    new_dict["customer_name"] = name
    new_dict["customer_address"] = address
    new_dict["customer_phone"] = phone
    new_dict["time_ordered"] = time.ctime()
    new_dict["items"] = items
    new_dict["courier"] = chosen_cour

    save_order_to_db(new_dict)

def change_status(orders, order_status):

    view_order(orders)

    user_input = int(input("Which index do you want to change the status of? "))
    clear()
    idx = 0
    for status in order_status:
        idx += 1
        print(f" {idx} | {status["status"]}")
    print() 
    status_index = int(input("What would you like to change this status to? "))
    new_status = order_status[status_index-1]

    order = orders[user_input-1]
    order["status"] = new_status["id"]

    # finds #id in order, if it cannot find, uses index instead
    record_id = order.get("id", status_index) # index in CLI does not always equate to DB id
    update_order_to_db(order, record_id)

def update_order(orders):
    view_order(orders)

    order_index = int(input("Which index do you want to update? "))
    clear()

    order = orders[order_index-1]
    for key, value in order.items():
        if key == "id" and "time_ordered":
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

def delete_order(orders):
    view_order(orders)
    user_input = (input("Which index do you want to delete? "))
    clear()


    order = orders[int(user_input)-1]

    id = order.get("id", user_input)
    
    delete_order_from_db("orders", str(id))


    print("The order has been succesfully deleted\n")
