import json
from math import isfinite
from time import sleep
# The class that is responsible for the features of the digital grocery list(adding, viewing, deleting, etc.)
class DigitalGroceryList:
    # Initialized variables that will be used in this class
    def __init__(self):
        self.grocery_list = []
    # The function that adds a new item into the grocery list
    def add_item(self, item_function):
        item = item_function("Item", "item that you want to add into the grocery list")
        category = item_function("Category", f"category of the item {item}(Fruits, Diary, etc.)")
        amount = item_function("Amount", f"amount of {item}(s) you got")
        price = item_function("Price", f"price of one {item}")
        print(f"\n{amount} {item}(s) has been added into the grocery list.(ID: {len(self.grocery_list)+1})")
        self.grocery_list.append({"ID": len(self.grocery_list)+1, "Item": item, "Category": category, "Amount": amount, "Price": price*amount, "Bought": False})
    # The function that displays the items or the total amount/price
    def display_function(self, parameter: str | None = None, filter: str | None = None, filter_value=None, text: str = ""):
        if not self.grocery_list:
            print("\nNo data found.")
            return
        display_text = "|ID|Item|Category|Amount|Price|Bought|"
        if filter is None and parameter is None:
            print(f"\nGroceries: \n{display_text}")
            for item_info in self.grocery_list:
                print(f"{item_info['ID']}  {item_info['Item']}   {item_info['Category']}   {item_info['Amount']}   {item_info['Price']:.2f}   {'\u2705' if item_info['Bought'] else '\u274c'}")
            return
        if filter is not None:
            filter_value = filter_value(filter, f"{filter.lower()} {text}")
            if all(filter_value != item_info[filter] for item_info in self.grocery_list):
                print(f"\nNo such {filter.lower()} found.")
                return
        if parameter is not None:
            total = sum(item_info[parameter] for item_info in self.grocery_list) if filter is None else sum(item_info[parameter] for item_info in self.grocery_list if item_info[filter] == filter_value)
            print(f"\nThe total {parameter.lower()} is {total:.2f}.")
            return
        filtered_groceries = [item_info for item_info in self.grocery_list if item_info[filter] == filter_value]
        print(f"\nGroceries: \n{display_text}")
        for item_info in filtered_groceries:
            print(f"{item_info['ID']}  {item_info['Item']}   {item_info['Category']}   {item_info['Amount']}   {item_info['Price']:.2f}   {'\u2705' if item_info['Bought'] else '\u274c'}")
        return
    # The function that deletes an item from the grocery list
    def delete_item(self, id_function):
        if not self.grocery_list:
            print("\nNo data found.")
            return
        self.display_function()
        item_id = id_function(self.grocery_list)
        for item_info in self.grocery_list:
            if item_info["ID"] == item_id:
                self.grocery_list.remove(item_info)
                self.reload_ids()
                print(f"\nThe item with the ID number {item_id} has been deleted.")
                break
    # The function that clears all items
    def clear_items(self, clear_function):
        if not self.grocery_list:
            print("\nNo data found.")
            return
        if clear_function() == 'y':
            self.grocery_list.clear()
            print("\nThe grocery list has been cleared.")
            return
        print("\nOk we will proceed as usual.")
        return
    # The function that can edit an item
    def edit_item_attribute(self, category_function, id_function, item_function):
        if not self.grocery_list:
            print("\nNo data found.")
            return 
        print("DISCLAIMER: EDITING THE AMOUNT WILL CHANGE THE TOTAL PRICE")
        category = category_function()
        self.display_function()
        item_id = id_function(self.grocery_list)
        for item_info in self.grocery_list:
            if item_info["ID"] == item_id:
                initial_value = item_info[category]
                final_value = item_function(category, f"new version of the {category.lower()} of the item with the item ID {item_id}")
                if initial_value == final_value:
                    print(f"\nThe new {category.lower()} of the item with the item ID {item_id} is already the same.")
                    break
                if type(final_value) is int:
                    item_info["Price"] /= item_info[category]
                    item_info["Price"] *= final_value
                item_info[category] = final_value
                print(f"\nThe item with the item ID {item_id} has had it's {category.lower()} edited.")
                break
    # The function that marks an item as bought
    def mark_item(self, id_function):
        if not self.grocery_list:
            print("\nNo data found.")
            return
        self.display_function()
        item_id = id_function(self.grocery_list)
        for item_info in self.grocery_list:
            if item_info["ID"] == item_id:
                if not item_info["Bought"]:
                    item_info["Bought"] = True
                    print(f"\nThe item with the item ID {item_id} has been marked as bought.")
                    break
                print(f"\nThe item with the item ID {item_id} is already marked.")
                break
    # The function that unmarks an item
    def unmark_item(self, id_function):
        if not self.grocery_list:
            print("\nNo data found.")
            return
        self.display_function()
        item_id = id_function(self.grocery_list)
        for item_info in self.grocery_list:
            if item_info["ID"] == item_id:
                if item_info["Bought"]:
                    item_info["Bought"] = False
                    print(f"\nThe item with the item ID {item_id} has been unmarked.")
                    break
                print(f"\nThe item with the item ID {item_id} is already not marked.")
                break
    # The function that asks for a budget and checks if its eligible for the grocery list
    def check_budget_eligibility(self, item_function):
        if not self.grocery_list:
            print("\nNo data found.")
            return
        budget = item_function("Price", "budget")
        total_price = sum(item_info["Price"] for item_info in self.grocery_list)
        if budget == total_price:
            print("\nThe budget is eligible but you won't have anything leftover.")
            return
        elif budget > total_price:
            print(f"\nThe budget is eligible your leftover will be {budget-total_price:.2f}.")
            return
        budget_eligible_groceries = [item_info for item_info in self.grocery_list if total_price - item_info["Price"] <= budget]
        if not budget_eligible_groceries:
            print("\nThe budget is not eligible at all.")
            return
        print("\nThe budget is not eligible however if you remove")
        for item_info in budget_eligible_groceries:
            print(f"{item_info['Item']} and save {item_info['Price']:.2f} the budget will be enough for the grocery list.(Budget: {budget:.2f} | Total price afterward: {total_price-item_info['Price']:.2f} | Leftover: {budget-(total_price-item_info['Price']):.2f})")
            if len(budget_eligible_groceries) == 1:
                break
            print("or")
        print("You can enter a new budget.")
    # The function that reloads the ID's after deleting
    def reload_ids(self):
        for index, item_info in enumerate(self.grocery_list, start=1):
            item_info["ID"] = index
# The class that is responsible for the CLI commands which are mostly user inputs
class DigitalGroceryListCLI:
    # Initialized variables that will be used in this class
    def __init__(self):
        self.grocery_list = DigitalGroceryList()
        self.data = DigitalGroceryListJSON()
    # The function that asks for an user input
    def user_input(self, parameter: str, text: str) -> str | float | int:
        categories = {
            "Item": None,
            "Category": None,
            "Price": float,
            "Amount": int
        }
        while True:
            try:
                if categories[parameter] is None:
                    variable = input(f"Enter the {text} ->: ").capitalize().strip()
                    if variable:
                        return variable
                    print("Enter a valid input.")
                elif categories[parameter] is float:
                    variable = float(input(f"Enter the {text} ->: "))
                    if isfinite(variable) and variable > 0:
                        return variable
                    print("Enter a valid positive price input that isn't NaN or infinite.")
                else:
                    variable = int(input(f"Enter the {text} ->: "))
                    if variable > 0:
                        return variable
                    print("Enter a valid positive amount.")
            except ValueError as e:
                print(f"\n{e}\n")
    # The function that asks for an ID
    def id_input(self, storage: list) -> int:
        while True:
            try:
                item_id = int(input("Enter the ID ->: "))
                if 0 < item_id <= len(storage):
                    return item_id
                print("Enter a valid ID.")
            except ValueError as e:
                print(f"\n{e}\n")
    # The function that checks whether the user actually wants to clear the entire gorcery list or not
    def clear_items_input(self):
        while True:
            clear_input = input("Are you sure you want to clear all of the items?(y/n) ->: ").lower().strip()
            if clear_input in ("y", "n"):
                return clear_input
            print("Enter a valid option.(y/n)")
    # The function that asks the user what they want to edit
    def edit_item_attribute_input(self):
        while True:
            edit_input = input("Enter the attribute that you would like to edit(Item, Category, Amount, Price) ->: ").capitalize().strip()
            if edit_input in ("Item", "Category", "Amount", "Price"):
                return edit_input
            print("Enter a valid option.(Options: Item, Category, Amount, Price)")
    # The function that displays the options
    def display_options(self):
        print("""
\n1. Add a new item\n2. View items\n3. Delete an item\n4. Clear all items\n5. Edit an item\n6. Mark an item as bought\n7. Unmark an item\n8. View total price\n9. View amount of items found\n10. View the total price according to a specific category\n11. View the amount of items found according to a specific category\n12. Search for an item\n13. View items according to a specific category\n14. Set a budget and check its eligibility\n15. Exit
""")
    # The function that runs the program
    def run_program(self):
        print("--- DIGITAL GROCERY LIST ---")
        self.grocery_list.grocery_list = self.data.read_file()
        while True:
            self.display_options()
            option = input("Enter your option(1-15) ->: ").strip()
            if option == '1':
                self.grocery_list.add_item(self.user_input)
            elif option == '2':
                self.grocery_list.display_function()
            elif option == '3':
                self.grocery_list.delete_item(self.id_input)
            elif option == '4':
                self.grocery_list.clear_items(self.clear_items_input)
            elif option == '5':
                self.grocery_list.edit_item_attribute(self.edit_item_attribute_input, self.id_input, self.user_input)
            elif option == '6':
                self.grocery_list.mark_item(self.id_input)
            elif option == '7':
                self.grocery_list.unmark_item(self.id_input)
            elif option == '8':
                self.grocery_list.display_function("Price")
            elif option == '9':
                self.grocery_list.display_function("Amount")
            elif option == '10':
                self.grocery_list.display_function("Price", "Category", self.user_input, "(Fruits, Diary, etc.)")
            elif option == '11':
                self.grocery_list.display_function("Amount", "Category", self.user_input, "(Fruits, Diary, etc.)")
            elif option == '12':
                self.grocery_list.display_function(None, "Item", self.user_input)
            elif option == '13':
                self.grocery_list.display_function(None, "Category", self.user_input, "(Fruits, Diary, etc.)")
            elif option == '14':
                self.grocery_list.check_budget_eligibility(self.user_input)
            elif option == '15':
                print("Ok wait a moment...")
                sleep(1.5)
                print("Saving data...")
                self.data.write_file(self.grocery_list.grocery_list)
                sleep(2)
                print("Exiting...")
                sleep(1.5)
                break
            else:
                print("\nInvalid option.")
# The class that is responsible for the JSON data saving/parsing
class DigitalGroceryListJSON:
    # The function that validates the JSON structure before loading
    def validate_json(self, storage: list) -> bool:
        essential_keys_and_values = {"ID": (int, ), "Item": (str, ), "Category": (str, ), "Amount": (int, ), "Price": (float, int), "Bought": (bool, )}
        if type(storage) is not list:
            return False
        for index, item_info in enumerate(storage, start=1):
            if type(item_info) is not dict:
                return False
            if set(essential_keys_and_values.keys()) != set(item_info.keys()):
                return False
            if any(type(item_info[key]) not in value for key, value in essential_keys_and_values.items()):
                return False
            if item_info["ID"] != index:
                return False
        return True
    # The function that reads the file and loads it into the program
    def read_file(self):
        try:
            with open("grocery_list.json", encoding="utf-8") as f:
                storage = json.load(f)
                if self.validate_json(storage):
                    return storage
                print(f'\nThe JSON syntax is correct however there is some flaws about the validation therefore we will reset the grocery list.\nwe thank you for your understanding.')
                return []
        except FileNotFoundError:
            return []
        except OSError as e:
            print(f"\n{e}\n")
            return []
        except json.JSONDecodeError as e:
            print(f"\n{e}\nIt seems that the file contains corrupted JSON data.\nThis could happen if the creator of this program has updated the structure.\nSo therefore the grocery list will be reset.\nWe thank you for your understanding.\n")
            return []
    # The function that retrieves the data from the program and writes it into the file
    def write_file(self, storage: list):
        try:
            with open("grocery_list.json", "w", encoding="utf-8") as f:
                json.dump(storage, f, ensure_ascii=False, sort_keys=True, indent=4, allow_nan=False)
        except OSError as e:
            print(f"\n{e}\n")
DigitalGroceryListCLI().run_program()
