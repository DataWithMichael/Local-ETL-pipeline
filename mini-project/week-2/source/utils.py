import os

products = ["Beer", "Burger", "Corndog", "Iced Coffee", "Banana"]

def clear(): # clears terminal - any os
    os.system('cls' if os.name == 'nt' else 'clear')

#error handling function
def empty_basket():
    if len(products) == 0:
        print("You have no products in your basket!\n")
