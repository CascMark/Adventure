"""This is a class used to test game's functionalities and the first world"""

from src.worlds.world_base import World_Base
from src.item import Item
from src.character import Character
from rich.console import Console
console = Console()

class Tutorial(World_Base): #This is inheritance, it says that Tutorial is a world

    def __init__(self, world_name : str, description : str):
        super().__init__(world_name, description) #This calls the upper class constructor method (World_Base)
        self.items_in_world.append(Item("Wooden Sword", 10, "Just a wooden sword..."))
        self.enemies.append(Character("Goblin", 20, "enemy", "I will slaughter you!!!"))
        self.npcs.append(Character("Knight", 100, "friendly", "Hello boy, keep your eyes open!!!"))
        self.tutorial_status = 1

    def start_tutorial(self, name : str):


        hallway = World_Base("|- The hallway -|", "Just long wide corridoor...")

        self.exits = { "n" : hallway }

        print("\n")
        print(f"Hello {name}, this will be a safe place where you will learn the basics of the game!\n"
              f"When you enter a room or a new world a little description will be shown on screen and\n"
              f"you'll have access to 3 different main actions:\n"
              f"1- Interact\n"
              f"2- Pick\n"
              f"3- Move\n"
              f"Let's start from the first action:\n"
              f"\n"
              f"1) INTERACT:\n")

        print(
        f"""
        When you are inside a room, pay close attention to the description.
        It can reveal hidden secrets or simply help you understand what our main character can interact with!

        The 'interact' command can be used to:
        1- Talk to a friendly NPC
        2- Fight an enemy

        Let's look at them one by one. First, let's try talking to someone!
        By your side, there is a tired, sitting knight. Let's see what he has to say...

        To interact, try typing:
        'interact Knight' (Make sure to use the exact name you find in the description!!!)
        """)

    def progress_tutorial(self, action_done: str):
        if self.tutorial_status == 1 and action_done == "interact":
            self.tutorial_status = 2

            console.print("\n[bold green]Well done, you successfully interacted with the knight![/bold green]\n")
            print(
                f"""
Now let's move to the second action:

2) PICK:

        In this room there is a Wooden Sword on the ground.
        Try to pick it up by typing:
        'pick Wooden Sword'
        
        
        """)



