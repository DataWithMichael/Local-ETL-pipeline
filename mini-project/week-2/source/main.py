from orders import view_order, add_order, update_order, order_status, delete_order
from products import view_prod, add_prod, update_prod, delete_prod
from utils import clear, products

#global variables
couriers = []

# ascii art for a bit of flare
def main_menu(): # start up menu
    print("Welcome to my cafe courier service!\n")
    print("    (  )   (   )  )\n     ) (   )  (  (\n     ( )  (    ) )\n     _____________\n    <_____________> ___\n    |             |/ _ \\")
    print("    |               | | |\n    |               |_| |\n ___|             |\\___/\n/    \\___________/    \\\n\\_____________________/\n")
    print("What would you like to do?")
    print(" 0 | Exit program")
    print(" 1 | Product menu")
    print(" 2 | Orders menu\n\n")

def prod_menu(): #print product menu
    print(" 0 | RETURN TO MAIN MENU")
    print(" 1 | VIEW ALL PRODUCTS")
    print(" 2 | INPUT PRODUCTS")
    print(" 3 | UPDATE EXISTING PRODUCTS")
    print(" 4 | DELETE PRODUCTS\n\n")

def order_menu(): #print order menu
    print(" 0 | RETURN TO MAIN MENU")
    print(" 1 | VIEW ORDERS LIST")
    print(" 2 | NEW ORDER")
    print(" 3 | UPDATE ORDER STATUS")
    print(" 4 | UPDATE EXISTING ORDER")
    print(" 5 | DELETE ORDER\n\n")


def run_main():
    main_menu()
    user_input = int(input("Please select one of the options: "))
    print()
    if user_input == 0:
        exit()  #func to exit program
    elif user_input == 1:
        clear()
        run_prod()
    elif user_input == 2:
        clear()
        run_order()
    else:
        clear()
        print("Please try a valid option\n")

def run_prod():
    while True:
        prod_menu()
        user_input = int(input("Please select one of the options: "))
        print()
        if user_input == 0:
            clear()
            run_main()
        elif user_input == 1:
            view_prod(products)
        elif user_input == 2:
            add_prod()
        elif user_input == 3:
            update_prod()
        elif user_input == 4:
            delete_prod()
        else:
            clear()
            print("Please try a valid option\n")

def run_order():
    while True:
        order_menu()
        user_input = int(input("Please select one of the options: "))
        print()
        if user_input == 0:
            clear()
            run_main()
        elif user_input == 1:
            clear()
            view_order()
        elif user_input == 2:
            add_order()
        elif user_input == 3:
            order_status()
        elif user_input == 4:
            update_order()
        elif user_input == 5:
            delete_order()
        else:
            clear()
            print("Please try a valid option\n")

run_main()  #runs the program

# optional function for later due to repeated code: print order list.
