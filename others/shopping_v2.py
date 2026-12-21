option_list = ["Add item", "Show list", "Remove item", "Update price", "Quit"]
product_list = {}
for index, name in enumerate(option_list):
        print(f"{index+1}.{name}")
while True:
    cmd = input("Choose the option: ")
    if cmd == "Add item" or cmd == "1":
        prod_name = input("Enter the product name: ")
        while True:
            try:
                prod_cost = float(input("Enter the product price: "))
                product_list[prod_name] = prod_cost
                break
            except ValueError:
                print("Please enter the number like 46 or 46.5")
    elif cmd == "Show list" or cmd == "2":
        total_cost = 0.0
        for index, (key, value) in enumerate(product_list.items()):
            total_cost = total_cost + value
            print(f"{index + 1}. {key} -> {value}")
        print(f"Total cost: {total_cost}")
    elif cmd == "Remove item" or cmd == "3":
        removing_item = input("Enter the item need to be removed: ")
        if removing_item in product_list:
            product_list.pop(removing_item, None)
        else:
            print("Item not found")
    elif cmd == "Update price" or cmd == "4":
        prod = input("Choose the product: ")
        if prod in product_list:
            while True:
                try:
                    new_price = float(input("Enter the new price: "))
                    product_list[prod] = new_price
                    break
                except ValueError:
                    print("Please enter the number like 46 or 46.5")
        else:
            print("Product not found")
    elif cmd == "Quit" or cmd == "5":
        print("Thanks! Welcome again")
        break
    else:
        print("Invalid command")