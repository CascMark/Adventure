"""This is a class used to test game's functionalities and the first world"""

from src.worlds.world_base import World_Base

class Tutorial(World_Base): #This is inheritance, it says that Tutorial is a world

    def __init__(self, world_name : str, description : str):
        super().__init__(world_name, description) #This calls the upper class constructor method (World_Base)

    def start_tutorial(self):
        print("\n")
        print("Let's start from the movement: \n")
        print("You will be able to select 4 different movemente options:\n"
              "-Nord\n"
              "-East\n"
              "-South\n"
              "-West\n"
              "Every time you're in a room, you will choose any of these 4 options by typing N/n, S/s, E/e or W/w\n"
              "After entering a room, a little description will be shown on screen\n")

        print("Let's try!\n")
        print("\n")
        print("Try to go north")




