"""Class used for describing the entity "characher" """

from src.item import Item
from rich.console import Console
console = Console()

class Character:

    #Class constructor
    def __init__(self, name : str, health : int , status : str, description : str):
        self.name = name #Defines character's name
        self.health = health #Defines character's health
        self.status = status #Defines character's status (enemy/friendly or the main character)
        self.description = description #Defines character's description
        self.inventory = [] #Defines character's inventory
        self.skills = [] #Defines character's skills

    def __repr__(self):
        return f"Character(name='{self.name}', health={self.health}, status='{self.status}')"

    def is_alive(self):
        return self.health > 0

    def add_item(self, item_name : Item):
        self.inventory.append(item_name)
        print(f"{item_name} has been added to inventory")

    def remove_item(self, item_name : Item):
        self.inventory.pop(item_name)
        print(f"{item_name} has been removed from inventory")

    def show_description(self):
        if self.status == "friendly":
            console.print(f"[blue]{self.description}[/blue]")
        else:
            console.print(f"[red]{self.description}[/red]")

    def show_inventory(self):
        if self.status == "main":
            if not self.inventory: #if not is used to check whenever the inventory is empty
                print("Inventory is empty")
            else:
                print(f"- - - - {self.name}'S INVENTORY: - - - -")
                for i, item in enumerate(self.inventory, start = 1): #enumerate is used in this case to print an enumerated list, start is used to start printing from index = 1
                    print(f"{i} : {item}")

#This section is used for testing the current class
if __name__ == "__main__":
    print("--- TEST FOR THIS CLASS ---")
    main_character = Character("Marco", 100, "main")
    print(main_character.is_alive())
    main_character.show_inventory()