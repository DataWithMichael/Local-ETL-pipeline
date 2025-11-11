from utils import couriers, empty_couriers

def view_cour(): # loops over the couriers list and prints
    if len(couriers) <= 0:
        empty_couriers()
    for courier in couriers:
        print(f"{courier["name"]}: {courier["phone"]}")
    print()

def new_cour(): # appends a new input to the courier list
    new = input("What courier do you want to use? ")
    couriers.append(new)

def update_cour(): # updates a specific courier value with a user input value
    if len(couriers) <= 0:
        empty_couriers()
    idx = 0
    for courier in couriers:
        idx += 1
        print(f" {idx} | {courier}")
    print()
    user_input = int(input("What index do you want to change? "))
    new_courier = input(f"What courier would you like to change {couriers[user_input - 1]} to? ")
    couriers[user_input - 1] = new_courier

def delete_cour(): # deletes a specific element in courier list
    if len(couriers) <= 0:
        empty_couriers()
    idx = 0
    for courier in couriers:
        idx += 1
        print(f" {idx} | {courier}")
    print()
    user_input = int(input("What index do you want to delete? "))
    couriers.pop(user_input-1)