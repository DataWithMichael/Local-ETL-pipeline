from utils import couriers, empty_couriers, clear, check_num

def view_cour(): # loops over the couriers list and prints

    # load_cour() from SQL DB

    if len(couriers) <= 0:
        empty_couriers()
    print("~ COURIERS ~")
    idx = 0
    for courier in couriers:
        idx += 1
        print(f" {idx} | {courier["name"]}: {courier["phone"]}")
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

    couriers.append(new_dict) # append new dict to existing dict

    # save_cour() save data into DB

def update_cour(): # updates a specific courier value with a user input value

    # load_cour()
    # id == index

    if len(couriers) <= 0:
        empty_couriers()
    view_cour()

    counter = 0
    index = int(input("What index would you like to change? "))
    for courier in couriers:
        counter += 1
        if counter == index:
            if index > len(couriers) or index <= 0: #err handling - if chosen index does not exist
                print("try again")
                update_cour() # restart function
            new_cour = input(f"What courier would you like to replace {courier["name"]} with? ").title()
            if new_cour == "": # if input is empty, keeps old value
                print("nothing entered... courier has not changed\n")
                new_cour = courier["name"]
            courier["name"] = new_cour # replaces old courier with user input courier

            new_phone = input(f"What phone number would you like to replace {courier["phone"]} with? ").title()
            if new_phone == "":
                print("nothing entered... phone number has not changed\n")
                new_phone = courier["phone"]
            courier["phone"] = new_phone # replaces old phone with user input phone

def delete_cour(): # deletes a specific element in courier list

    # load_cour()

    if len(couriers) <= 0:
        empty_couriers()
    view_cour()
    index = int(input("What index do you want to delete? "))
    print()
    if index > len(couriers) or index <= 0:   #err handling - cannot choose index that 
        print("try again\n")
        delete_cour()
    couriers.pop(index-1)