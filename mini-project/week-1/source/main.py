import os

#global variables
products = ["Beer", "Cheeseburger", "Corndog", "Iced Coffee", "Banana"]
couriers = []

def clear(): # clears terminal - any os
    os.system('cls' if os.name == 'nt' else 'clear')

# ascii art for a bit of flare
def main_menu(): # start up menu
    print("Welcome to my cafe courier service!\n")
    print("    (  )   (   )  )\n     ) (   )  (  (\n     ( )  (    ) )\n     _____________\n    <_____________> ___\n    |             |/ _ \\")
    print("    |               | | |\n    |               |_| |\n ___|             |\\___/\n/    \\___________/    \\\n\\_____________________/\n")
    print("What would you like to do?")
    print(" 0 | Exit program")
    print(" 1 | Product menu\n\n")

def prod_menu(): #print product menu

    
    print(" 0 | RETURN TO MAIN MENU")
    print(" 1 | VIEW ALL PRODUCTS")
    print(" 2 | INPUT PRODUCTS")
    print(" 3 | UPDATE EXISTING PRODUCTS")
    print(" 4 | DELETE PRODUCTS\n\n")

def view_prod(products):
    clear()

    if len(products) == 0: # err handling
        empty_basket()
        run_prod()
        
    new = sorted(products, key=len)
    max_len = len(new[len(new)-1]) + 2
    counter = 0

    for top in range(max_len+2):
        print("=", end="")  # default end for print() is \n, this makes it nothing
    print()
    while counter < max_len: # overly complicated ascii art border around the product list
        for prod in products:
            print("|", end="")
            counter = 0 # counter needed to check the total number of lines to get the right edge of the box
            for c in prod: # prints the char in the string while increasing the counter
                print(c, end="")
                counter += 1
            if counter != max_len:
                while counter < max_len: #fills in the gaps with " " until the end of the box, using the counter as a marker
                    print(" ", end="")
                    counter += 1
                print("|") # prints | at the end of the box
    for bottom in range(max_len+2): # prints bottom row of box
        print("=", end="")
    print("\n")
    run_prod()

def add_prod():
    clear()
    prod = input("What products would you like? ").title()
    print()
    products.append(prod)   #appends new product to end of list
    run_prod()

def update_prod():
    clear()
    num = 0
    if len(products) == 0: #err handling
        empty_basket()
        run_prod()
    for x in products:
        num += 1
        print(num," | ", x)   #loops through indexes and products
    index = int(input("What index would you like to change? "))
    if index > len(products) or index <= 0: #err handling - if chosen index does not exist
        print("try again")
        update_prod()   
    new_prod = input(f"What would you like to replace {products[index-1]} with? ").title()
    products[index-1] = new_prod #replaces chosen index with user input
    run_prod()

def delete_prod():
    clear()
    num = 0
    if len(products) == 0:  #err handling
        empty_basket()
        run_prod()
    for x in products:
        num += 1    #starts index from 1 
        print(num, x)
    index = int(input("What index would you like to delete? "))
    print()
    if index > len(products) or index <= 0:   #err handling - cannot choose index that 
        print("try again\n")
        delete_prod()   #restarts function
    products.pop(index-1)   #removes chosen index from list
    run_prod()    

def run_main():
    main_menu()
    user_input = int(input("Please select one of the options: "))
    print()
    if user_input == 0:
        exit()  #func to exit program
    elif user_input == 1:
        clear()
        run_prod()
    else:
        print("Please try a valid option")

def run_prod():
    prod_menu()
    user_input = int(input("Please select one of the options: "))
    print()
    if user_input == 0:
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
        print("Please try a valid option")

#error handling function
def empty_basket():
    if len(products) == 0:
        print("You have no products in your basket!\n")


run_main()  #runs the program