def show_menu():
    option_list = ["Add item", "Show list", "Remove item", "Update price", "Quit"]
    for index, option in enumerate(option_list):
        print(f"{index + 1}.{option}")


def ask_name(ques):
    return input(ques)

def ask_price(ques):
    while True:
        try:
            return float(input(ques))
        except ValueError:
            print("Please enter the number like 46 or 46.5")

def add_item(name_ques, price_ques, prod_list):
    prod_name = ask_name(name_ques)
    prod_price = ask_price(price_ques)
    prod_list[prod_name] = prod_price

def remove_item(prod_list):
    while True:
        prod_name = ask_name("Enter the item need to be removed: ")
        if prod_name in prod_list:
            prod_list.pop(prod_name, None)
            break
        else:
            print("Item not found")

def update_price(prod_list):
    while True:
        try:
            prod_name = ask_name("Choose the product: ")
            if prod_name in prod_list:
                prod_price = ask_price("Enter the new price: ")
                prod_list[prod_name] = prod_price
                break
            else:
                print("Product not found")
        except ValueError:
            print("Invalid command")
    

def show_list(prod_list):
    total_cost = 0.0
    for index, (key, value) in enumerate(prod_list.items()):
        total_cost = total_cost + value
        print(f"{index + 1}. {key} -> {value}")
    print(f"Total cost: {total_cost}")

def main():
    product_list = {}
    show_menu()
    while True:
        cmd = input("Choose the option: ")
        if cmd == "Add item" or cmd == "1":
            add_item("Enter the product name: ", "Enter the product price: ", product_list)
        elif cmd == "Show list" or cmd == "2":
            show_list(product_list)
        elif cmd == "Remove item" or cmd == "3":
            remove_item(product_list)
        elif cmd == "Update item" or cmd == "4":
            update_price(product_list)
        elif cmd == "Quit" or cmd == "5":
            print("Thanks! Welcome again")
            break
        else:
            print("Invalid command")

main()


