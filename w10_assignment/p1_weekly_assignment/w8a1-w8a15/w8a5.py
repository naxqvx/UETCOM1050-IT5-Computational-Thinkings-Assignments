import time
class ShoppingCart:
    def __init__(self):
        self.cart = []
    def add(self, name, price):
        prod = {
            "Name" : name,
            "Price" : price
        }
        self.cart.append(prod)
    def remove(self, name):
        for item in self.cart:
            if item["Name"].lower() == name.lower():
                self.cart.remove(item)
    def is_empty(self):
        return len(self.cart) == 0
    def total_price(self):
        res = 0
        for item in self.cart:
            res += item["Price"]
        return res
    def display_cart(self):
        if self.is_empty(self.cart):
            print("The cart is empty.")
            return
        for item in self.cart:
            print(*item)
    def clear(self):
        self.cart.clear()
sc = ShoppingCart()
while True:
    print("==========MENU==========")
    print("Which query do you want choose? (type from 2 to 7)")
    print("2. Add a product to cart")
    print("3. Remove a product from the cart")
    print("4. Check if the cart was empty")
    print("5. Calculate the total price of the cart")
    print("6. Display every products in the cart")
    print("7. Clear the cart")
    line = input()
    if line == "2":
        name, price = map(str, input("Please type name and price of the product you wanted to add: ").split())
        while "-" in price:
            price = input("Price of the product has to be positive or zero! You will have to type the price again: ")
            sc.add(name, price)
            print("Please wait...")
            time.sleep(1.5)
            print("Done! The new product was just added to the cart!")
    elif line == "3":
        name = input("Please type name of the product you wanted to remove: ")
        sc.remove(name)
        print("Please wait...")
        time.sleep(1.5)
        print("Done! The product was just removed from the cart!")
    elif line == "4":
        print("Please wait...")
        time.sleep(1.5)
        if sc.is_empty():
            print("Done! The cart is empty.")
        else:
            print("Done! The cart is not empty.")
    elif line == "5":
        print("Please wait...")
        time.sleep(1.5)
        print(f"Done! Total price of the cart is: {sc.total_price()}")
    elif line == "6":
        print("Please wait...")
        time.sleep(1.5)
        print("Done! All products in the cart should be displayed below this line now!")
        sc.display_cart()
    elif line == "7":
        print("Please wait...")
        time.sleep(1.5)
        sc.clear()
        print("Done! The cart is now cleared.")
    else:
        line = input("Invalid input! You will have to type it again: ")
    print("Do you want to leave? (yes/no)")
    status = input()
    if status == "yes":
        break