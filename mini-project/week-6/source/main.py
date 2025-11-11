from orders import view_order, add_order, update_order, change_status, delete_order
from products import view_prod, add_prod, update_prod, delete_prod
from couriers import view_cour, add_cour, update_cour, delete_cour
from utils import clear
from menus import prod_menu, main_menu, courier_menu, order_menu
from db_connect import load_prod, load_cour, load_orders, load_order_status

def run_main(): # main menu core code
    main_menu()
    user_input = (input("Please select one of the options: "))
    print()
    if user_input == "0":
        exit()  #func to exit program
    elif user_input == "1":
        clear()
        run_prod()
    elif user_input == "2":
        clear()
        run_cour()
    elif user_input == "3":
        clear()
        run_order()
    else:
        clear()
        print("please try a valid answer")
        run_main()

def run_prod(): # product menu core code
    while True:

        products = load_prod() # I can pre-load the products at the start of the menu function to avoid running the load_-() function repetitvely 
        
        prod_menu()
        user_input = (input("Please select one of the options: "))
        print()

        if user_input == "0":
            clear()
            run_main()
        elif user_input == "1":
            clear()
            view_prod(products)
        elif user_input == "2":
            add_prod()
        elif user_input == "3":
            update_prod(products)
        elif user_input == "4":
            delete_prod(products)
        else:
            clear()
            print("Please try a valid option\n")

def run_cour(): # courier menu core code
    while True:
        couriers = load_cour()

        courier_menu()
        user_input = (input("Please select one of the options: "))
        print()

        if user_input == "0":
            clear()
            run_main()
        elif user_input == "1":
            clear()
            view_cour(couriers)
        elif user_input == "2":
            clear()
            add_cour()
        elif user_input == "3":
            clear()
            update_cour(couriers)
        elif user_input == "4":
            clear()
            delete_cour(couriers)
        else:
            clear()
            print("Please try a valid option\n")

def run_order(): # order menu core code
    while True:
        order_status = load_order_status()
        orders = load_orders()

        order_menu()
        user_input = (input("Please select one of the options: "))
        print()

        if user_input == "0":
            clear()
            run_main()
        elif user_input == "1":
            clear()
            view_order(orders)
        elif user_input == "2":
            products = load_prod()
            couriers = load_cour()
            add_order(products, couriers)
        elif user_input == "3":
            change_status(orders, order_status)
        elif user_input == "4":
            update_order(orders)
        elif user_input == "5":
            delete_order(orders)
        else:
            clear()
            print("Please try a valid option\n")


#runs the program
run_main()

# do not use int(input()) to avoid err handling