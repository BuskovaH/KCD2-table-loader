from helpers import *
from character import Character, CharacterError
from item import Item, lookup_item
from printers import *

#investigate the error that generates when i searched for Gartered hose
#I'll handle references to files entirely in config.py in the next commit for */aesthetics/*
#Responsible garbage recycling - make sure the Localization and Item files are loaded as few times as possible.
#RNG pocket contents, money, and item quality - I don't know the shape of the distribution yet.
#Unnamed NPCs - honestly a lot of work with no reward

while True:
    switch = input('''
        What do you want to pull from the game files?
        'c' - character
        'i' - item
        'e' - exit program
        ''')
    match switch:
        case "c":
            try:
                c = Character(input("Give me the name of the person:\n"))
                infobox = Infobox.create(c)
                print(infobox)
                wants_inventory_switch = input("Want to output their inventory? (y/n)\n")
                if wants_inventory_switch == "y":
                    print(c)
            except CharacterError as e:
                print(e)
        case "i":
            lookup_item()
        case "e":
            break
        case _:
            print("idk what that means")
