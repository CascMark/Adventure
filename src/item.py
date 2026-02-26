"""This class defines the items that can be stored in main character's inventory"""

class Item:

    def __init__(self, item_name : str, damage : int, description : str):
        self.item_name = item_name
        self.damage = damage
        self.description = description

    def __repr__(self):
        return f"Item(item_name: {self.item_name}, damage: {self.damage}, description: {self.description}"

    