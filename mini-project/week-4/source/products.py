from utils import empty_basket, clear, products

def view_prod():
    clear()

    prod_names = []
    for name in products:
        prod_names.append(name["name"]) # create list of names

    prod_prices = []
    for price in products:
        prod_prices.append(price["price"]) # create list of prices

    if len(products) <= 0: # err handling
        empty_basket()
    new = sorted(prod_names, key=len)
    max_len = len(new[len(new)-1]) + 2 # gets length of longest product
    counter = 0
    idx = 0

    print("~ MENU ~")
    for top in range(max_len+17):
        print("=", end="")  # default end for print() is \n, this makes it nothing
    print()
    while counter < max_len: # overly complicated ascii art border around the product list
        for prod, price in zip(prod_names, prod_prices): # zip() is used to loop through multiple lists consecutively
                idx += 1
                print(f"| {idx} |", end="")
                counter = 0 # counter needed to check the total number of lines to get the right edge of the box
                for c in prod: # prints the char in the string while increasing the counter
                    print(c, end="")
                    counter += 1
                if counter != max_len:
                    while counter < max_len: #fills in the gaps with " " until the end of the box, using the counter as a marker
                        print(" ", end="")
                        counter += 1
                    print(f"  |  {price}  ", end="")
                    print("|") # prints | at the end of the box
        for bottom in range(max_len+17): # prints bottom row of box
            print("=", end="")
        print("\n")

def add_prod():
    new_dict = {"name": "",
                "price": ""}
    clear()
    prod_input = input("What products would you like? ").title()
    price_input = input("How much is this product? (£.pp)").title()
    print()
    new_dict["name"] = prod_input
    new_dict["price"] = price_input
    products.append(new_dict)  #appends new product to end of list

def update_prod():
    clear()
    num = 0
    if len(products) == 0: #err handling
        empty_basket()

    for x in products:
        num += 1
        print(num," | ", x)   #loops through indexes and products
    view_prod()

    counter = 0
    index = int(input("What index would you like to change? "))
    for product in products:
        counter += 1
        if counter == index:
            if index > len(product) or index <= 0: #err handling - if chosen index does not exist
                print("try again")
                update_prod()
            # elif index == "":
            #     print("nothing entered... product has not changed")
            #     new_prod = product
            new_prod = input(f"What product would you like to replace {product["name"]} with? ").title()
            new_price = input(f"What price would you like to replace {product["price"]} with? ").title()
            product["name"] = new_prod # replaces old product with user input product
            product["price"] = new_price # replaces old price with user input price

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
