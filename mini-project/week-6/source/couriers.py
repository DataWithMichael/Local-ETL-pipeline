from utils import empty_couriers, clear, check_num
from db_connect import load_cour, save_cour_to_db, update_cour_to_db, delete_from_db

def view_cour(couriers): # loops over the couriers list and prints

    if len(couriers) <= 0:
        empty_couriers(couriers)
    print("~ COURIERS ~")
    idx = 0
    for idx, courier in enumerate(couriers, start=1):
        print(f"{idx}: {courier['name']} - {courier['phone']}")
    print()

def add_cour(): # appends a new input to the courier list
    new_dict = {"name": "",
                "phone": ""}
    clear()
    while True:
        new_cour = input("What courier do you want to use? ").title()
        new_phone = input("What is the courier's phone number? ").title()
        if new_phone and new_cour != "": # loop if nothing is entered
            break
    new_dict["name"] = new_cour
    new_phone = check_num(new_phone) # runs number through format checker
    new_dict["phone"] = new_phone

    save_cour_to_db(new_dict)

def update_cour(couriers): # updates a specific courier value with a user input value

    if len(couriers) <= 0:
        empty_couriers(couriers)

    view_cour(couriers)

    index = int(input("What index would you like to change? "))
    if index > len(couriers) or index <= 0:  # error handling - if chosen index does not exist
        print("Index does not exist, please try again")
        update_cour(couriers)
        return
    
    courier = couriers[index - 1] # get specific dict you want to change

    
    new_cour = input(f"What courier would you like to replace {courier["name"]} with? ").title()
    if new_cour == "":
        print("nothing entered... courier has not changed\n")
        new_cour = courier["name"]
    courier["name"] = new_cour # replaces old product with user input product

    new_phone = input(f"What phone would you like to replace {courier["phone"]} with? ").title()
    if new_phone == "":
        print("nothing entered... phone has not changed\n")
        new_phone = courier["phone"]
    courier["phone"] = new_phone # replaces old phone with user input phone

    record_id = courier.get("id", index)
    update_cour_to_db(courier, record_id)

def delete_cour(couriers): # deletes a specific element in courier list
    clear()

    if len(couriers) <= 0:
        empty_couriers(couriers)
    view_cour(couriers)
    index = int(input("What index do you want to delete? "))
    print()
    if index > len(couriers) or index <= 0:   #err handling - cannot choose index that 
        print("try again\n")
        delete_cour(couriers)

    courier = couriers[index-1]
    name = courier["name"]
    phone = courier["phone"]
    
    delete_from_db("couriers","phone",name, phone)