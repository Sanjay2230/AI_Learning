names_list = []
option_list = ["Add item", "Show list", "Remove item", "Replace item", "Quit"]
for index, name in enumerate(option_list):
        print(f"{index+1}.{name}")
while True:
    command = input("Choose the option: ")
    if command == "Add item" or command == "1":
         add_cmd = input("Enter the name to add: ")
         names_list.append(add_cmd)
    elif command == "show list" or command == "2":
         for index, name in enumerate(names_list):
              print(f"{index + 1}.{name}")
    elif command == "Remove item" or command == "3":
         removing_name = input("Enter which name to be removed: ")
         if(removing_name in names_list):
              names_list.remove(removing_name)
         else:
              print("Item not found")
    elif command == "Replace item" or command == "4":
         repl_index = int(input("Enter the item index to be replaced: "))
         new_name = input("Enter the name to be replace: ")
         names_list[repl_index-1] = new_name
    elif command == "Quit" or command == "5":
         print("Goodbye!")
         break
    else:
         print("Invalid command")

