"""This class is used to define the structure that all the worlds will follow"""

class World_Base:

    def __init__(self, world_name : str, description : str):
        self.world_name = world_name
        self.description = description
        self.exits = {} #This is a dictionary, we will use it has a "map" of the main locations reachable / actions executable
        self.items_in_world = []
        self.enemies = []
        self.npcs = []

    def __repr__(self):
        return f"This is {self.world_name} 's world!"

    def show_world_description(self):
        print(f"- - - {self.world_name} - - -")
        print(f"{self.description}")