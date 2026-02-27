"""This class manages the logic and the game flow"""

from src.worlds.tutorial import Tutorial
from src.worlds.world_base import World_Base
from src.character import Character
from src.item import Item


class Engine:

    def __init__(self):
        self.main_ch = None
        self.current_world = None
        self.is_running = True

    def setup(self):


        main_ch_name = input("Insert your name: ")
        self.main_ch = Character(main_ch_name, 100, "main")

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

    def interaction(self, command : str, entity : Character):
        if entity.status == "friendly":
            entity.show_description()
        if entity.status == "enemy":
            print(f"Are you sure you want to fight: {entity.name} ?  (y/n)")


    def game_loop(self): #We will use this later to define the main game loop

        while self.is_running:

            command = input("\nWhat's your move? (N, S, E, W or 'quit'): ").lower().strip()

            if command == "quit":
                print("Thanks for playing!")
                self.is_running = False

            # Controlla se il comando è una direzione valida nella stanza attuale
            elif command in self.current_world.exits:
                # SPOSTAMENTO: cambiamo l'oggetto stanza
                self.current_world = self.current_world.exits[command]
                # Mostriamo la descrizione della NUOVA stanza
                self.current_world.show_world_description()

            else:
                print("You can't go that way or invalid command!")