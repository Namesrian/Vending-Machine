# Lists of items in the Vending Machine
items = {
    1: {"name": "Pepsi",
        "price": 3.5,
        "stock": 5,     },

    2: {"name": "Cola",
        "price": 3.5,
        "stock": 0,     },

    3: {"name": "Dorito",
        "price": 2.5,
        "stock": 3,     },

    4: {"name": "Chocolate",
        "price": 1.5,
        "stock": 2,     },

    5: {"name": "Water",
        "price": 1,
        "stock": 5,     },
}

# Print the list of item(s)
for key, product in items.items():
    print(f"{key} {product['name']} : {product['price']}")

# User chooses item(s)
print("Please choose your item.")
# End of purchase

cart = []
totalprice = 0 

while True:
    choice = input("Enter 'Thank you' when done. "
    "\nPlease enter the number of your chosen item: ")
    # User selects items they want to purchase
    
    if choice == "Thank you": # When user starts to purchase 
        display_cart = {product: cart.count(product) for product in set(cart)} 

        # List of Purchase
        print("The items you wish to purchase are:")
        for product, quantity in display_cart.items():
            print(f"{product}: {quantity}") 
        
        print(f"Total Price: {totalprice:.2f}") 

        # Purchase process
        while True:
            cash= input(f"Enter amount of cash: ")
            try:
                cash = float(cash)
                break
            except ValueError:
                print("INVALID INPUT. Please enter a valid amount.")

        # Not enough to purchase
        if cash < totalprice:
            cashneeded = totalprice - cash
            print(f"Purchase needs {cashneeded:.2f} AED left.")
            while True:
                addcash= input("Please add more cash: ")
                try:
                    addcash = float(addcash)
                    cash += addcash
                    break  
                except ValueError:
                    print("INVALID INPUT. Please enter a valid number.")

        # Purchase 
        change = cash - totalprice
        print(f"Thank you, come again! Change: {change:.2f} AED.")
        break

    elif choice.isdigit(): 
        choice = int(choice)  

        # Items Stock
        if choice in items: 
            if items[choice]['stock'] == 0:  # Removes user input if food isn't in stock anymore.
                print(f"\n{items[choice]['name']} is OUT OF STOCK")
            else:  # Add to cart items in stock
                cart.append(items[choice]['name'])
                totalprice += items[choice]['price']
                items[choice]['stock'] -= 1 ## Subtracts the item by 1
                print(f"\nYou have ordered {items[choice]['name']}.")
                print(f"{items[choice]['name']} : {items[choice]['stock']} left")
        else:
            # Not in the list
            print("INVALID ITEM NUMBER.")
    else:
        print("INVALID INPUT. Please enter a number.")