from utils import empty_basket, clear, products

def view_prod(products):
    clear()
    if len(products) == 0: # err handling
        empty_basket()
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

def add_prod():
    clear()
    prod = input("What products would you like? ").title()
    print()
    products.append(prod)   #appends new product to end of list

def update_prod():
    clear()
    num = 0
    if len(products) == 0: #err handling
        empty_basket()
    for x in products:
        num += 1
        print(num," | ", x)   #loops through indexes and products
    index = int(input("What index would you like to change? "))
    if index > len(products) or index <= 0: #err handling - if chosen index does not exist
        print("try again")
        update_prod()   
    new_prod = input(f"What would you like to replace {products[index-1]} with? ").title()
    products[index-1] = new_prod #replaces chosen index with user input

def delete_prod():
    clear()
    num = 0
    if len(products) == 0:  #err handling
        empty_basket()
    for x in products:
        num += 1    #starts index from 1 
        print(num, x)
    index = int(input("What index would you like to delete? "))
    print()
    if index > len(products) or index <= 0:   #err handling - cannot choose index that 
        print("try again\n")
        delete_prod()   #restarts function
    products.pop(index-1)   #removes chosen index from list
