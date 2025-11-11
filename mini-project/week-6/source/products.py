from utils import empty_basket, clear
from db_connect import save_prod_to_db, update_prod_to_db, delete_from_db
from typing import List, Dict, Any

def view_prod(products):
    
    prod_names = []
    for name in products:
        prod_names.append(name["name"]) # create list of names

    prod_prices = []
    for price in products:
        prod_prices.append(f"{price["price"]:.2f}") # create list of prices

    if len(products) <= 0: # err handling
        empty_basket(products)
    new = sorted(prod_names, key=len)
    max_len = len(new[len(new)-1]) + 2 # gets length of longest product
    counter = 0
    idx = 0

    print("~ MENU ~")
    for top in range(max_len+18):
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
                    print(f"  |  £{price}  ", end="")
                    print("|") # prints | at the end of the box
        for bottom in range(max_len+18): # prints bottom row of box
            print("=", end="")
        print("\n")

def add_prod():
    new_dict = {"name": "",
                "price": ""}
    clear()
    prod_input = input("What products would you like? ").title()
    while True:
        price_input = input("How much is this product? (£.pp)").title()
        if not len(price_input) == 4 and price_input[1] == ".": # checks if price is in the correct format
            print("Try again in the correct format")
        else:
            break
    print()
    new_dict["name"] = prod_input
    new_dict["price"] = price_input

    save_prod_to_db(new_dict)
  
def update_prod(products):
    clear()

    # index == database_id

    if len(products) == 0: #err handling
        empty_basket(products)

    clear()
    view_prod(products) # prints product list with indexes

    index = int(input("What index would you like to change? "))
    if index > len(products) or index <= 0:  # error handling - if chosen index does not exist
        print("Index does not exist, please try again")
        update_prod(products)
        return

    product = products[index - 1] # get specific dict you want to change

    new_prod = input(f"What product would you like to replace {product["name"]} with? ").title()
    if new_prod == "":
        print("nothing entered... product has not changed\n")
        new_prod = product["name"]
    product["name"] = new_prod # replaces old product with user input product

    new_price = input(f"What price would you like to replace {product["price"]} with? ").title()
    if new_price == "":
        print("nothing entered... price has not changed\n")
        new_price = product["price"]
    product["price"] = new_price # replaces old price with user input price

    record_id = product.get("id", index) # index in CLI does not always equate to DB id
    update_prod_to_db(product, record_id)

def delete_prod(products):
    clear()

    if len(products) == 0:  #err handling
        empty_basket(products)
    clear()
    view_prod(products)
    index = (input("What index would you like to delete?\n(Enter nothing to go back <-) "))
    print()
    if index == "":
        return

    if int(index) > len(products) or int(index) <= 0:   #err handling - cannot choose index that 
        print("try again\n")
        delete_prod(products)   #restarts function

    product = products[int(index)-1]
    name = product["name"]
    price = product["price"]
    
    delete_from_db('products','price',name, price)
