from orders import view_order, add_order, update_order, order_status, delete_order
from products import view_prod, add_prod, update_prod, delete_prod
from couriers import view_cour, new_cour, update_cour, delete_cour
from utils import clear, get_courier, get_products, get_orders, save_courier, save_products, save_orders
from menus import prod_menu, main_menu, courier_menu, order_menu


def run_main(): # main menu core code
    main_menu()
    user_input = int(input("Please select one of the options: "))
    print()
    if user_input == 0:
        save_products()
        save_courier()
        save_orders()
        exit()  #func to exit program
    elif user_input == 1:
        clear()
        run_prod()
    elif user_input == 2:
        clear()
        run_cour()
    elif user_input == 3:
        clear()
        run_order()
    else:
        clear()
        print("Please try a valid option\n")

def run_prod(): # product menu core code
    while True:
        prod_menu()
        user_input = int(input("Please select one of the options: "))
        print()
        if user_input == 0:
            clear()
            run_main()
        elif user_input == 1:
            view_prod()
        elif user_input == 2:
            add_prod()
        elif user_input == 3:
            update_prod()
        elif user_input == 4:
            delete_prod()
        else:
            clear()
            print("Please try a valid option\n")

def run_cour(): # courier menu core code
    while True:
        courier_menu()
        user_input = int(input("Please select one of the options: "))
        print()
        if user_input == 0:
            clear()
            run_main()
        elif user_input == 1:
            clear()
            view_cour()
        elif user_input == 2:
            clear()
            new_cour()
        elif user_input == 3:
            clear()
            update_cour()
        elif user_input == 4:
            clear()
            delete_cour()
        else:
            clear()
            print("Please try a valid option\n")

def run_order(): # order menu core code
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


# gathers data from "databases"
get_courier()
get_products()
get_orders()

#runs the program
run_main()

# add arguments to functions -> try not to use global varibales
# add type hinting
