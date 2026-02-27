"""This class manages the logic and the game flow"""

from src.worlds.tutorial import Tutorial
from src.worlds.world_base import World_Base
from src.character import Character
from src.item import Item
from rich.console import Console
console = Console()


class Engine:

    def __init__(self):
        self.main_ch = None
        self.current_world = None
        self.is_running = True

    def setup(self):


        main_ch_name = input("Insert your name: ")
        self.main_ch = Character(main_ch_name, 100, "main", "")

        print(f"Hello {self.main_ch.name}")
        print("\n")

        answ = input("Would you like to start a quick tutorial? (y/n) ").lower()
        print("\n")
        if(answ == "y"):
            self.current_world = Tutorial("°._-' THE BEGINNING '-_.°", "In this world you will learn how everything works!")
            self.current_world.show_world_description()
            self.current_world.start_tutorial(self.main_ch.name)
            print("\n")


    def move(self, command : str):
        if command in self.current_world.exits:
            self.current_world = self.current_world.exits[command]
            self.current_world.show_world_description()
        else:
            print("You can't go that way\n")

    def pick(self, target_item_name: str):
        found = False
        for item in self.current_world.items_in_world:
            if item.item_name.lower() == target_item_name:
                self.current_world.items_in_world.remove(item)
                self.main_ch.add_item(target_item_name)
                found = True
                if hasattr(self.current_world, "progress_tutorial"):
                    self.current_world.progress_tutorial("pick")
                break
        if not found:
            print(f"There is no '{target_item_name}' on the ground here...")

    def interaction(self, command : str, entity : Character):
        if entity.status == "friendly":
            entity.show_description()
        if entity.status == "enemy":
            print(f"Are you sure you want to fight: {entity.name} ?  (y/n)")


    def game_loop(self): #We will use this later to define the main game loop

        while self.is_running:

            command = console.input("[green](>)  [/green]").lower().strip()
            words = command.split() #This method creates a list formed by the words in "command"

            if not words:
                continue

            action_command = words[0]

            if action_command == "move":
                pass

            if action_command == "pick":
                if len(words) > 1:
                    item_to_pick = " ".join(words[1:])
                    self.pick(item_to_pick)

            #JUST FOR TEST
            if action_command == "ciao":
                return

            if action_command == "interact":
                if len(words) > 1:
                    entity_to_interact = words[1]
                    found = False

                    for i in self.current_world.npcs:
                        if i.name.lower() == entity_to_interact:
                            self.interaction(action_command, i)
                            found = True
                            break

                    for i in self.current_world.enemies:
                        if i.name.lower() == entity_to_interact:
                            self.interaction(action_command, i)
                            found = True
                            break

                    if not found:
                        print(f"There is no {entity_to_interact} to interact with here...")
                    else:
                        if hasattr(self.current_world, "progress_tutorial"): #This method checks if the current_world has a method called "progress_tutorial"
                            self.current_world.progress_tutorial("interact")

