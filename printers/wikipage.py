#from helpers import Table
from character import Character, CharacterError
from item import Item
from .infoboxes import Infobox
import textwrap

class Wikipage:
    def __init__(self, thing):
        self.thing = thing
        contents = []

        self.static_article_tail = textwrap.dedent('''\
            ==Gallery==
            {{Expand}}
            <gallery>
            </gallery>
            ==Other languages==
            {{Localization}}''')

    @classmethod
    def create(cls, thing):
        if isinstance(thing, Character):
            return wikipage_character(thing)
        elif isinstance(thing, Item):
            return wikipage_item(thing)
        else:
            return wikipage_general(thing)

    def __repr__(self):
        lines = []
        lines.extend(self.body(self.thing))
        return "\n".join(lines)


class wikipage_character(Wikipage):
    def body(self, character):
        lines = []
        lines.append(str(Infobox.create(character)))
        lines.append(f"\'\'\'{{{{PAGENAME}}}}\'\'\' is a minor character in {{KCD2}}.")
        lines.append(textwrap.dedent('''\
            ==Biography==
            {{Expand}}
            ===Associated quests===
            {{Expand}}
            ==Inventory==
            {{Expand}}
            '''))
        lines.append(self.static_article_tail)
        return(lines)

class wikipage_item(Wikipage):
    def body(self, item):
        lines = []
        lines.append(str(Infobox.create(item)))
        lines.append(f"\'\'\'{{{{PAGENAME}}}}\'\'\' is a [[{item.properties["_tag"].lower()}/KCD2|{item.properties["_tag"].lower()}]] item in {{{{KCD2}}}}.")
        lines.append(f"==Description==\n{{{{Description|{item.description}}}}}")
        lines.append(f"==Acquisition==\n===Sold by===\n{{{{Sold by/table|{item.name}}}}}\n===Carried by===\n{{{{Inv list|{item.name}}}}}")
        lines.append(self.static_article_tail)
        return(lines)


class wikipage_general(Wikipage):
    def body(self, thing):
        lines = []
        return(lines)   


def generate_page(kind=None):
    """Ask for a character or an item by name and print its wiki page, infobox included.
    `kind` is "c" or "i"; if it is left out, it is asked for."""
    if kind is None:
        kind = input("Is it a character or an item? (c/i)\n")
    if kind not in ("c", "i"):
        print("I only know 'c' (character) and 'i' (item).")
        return
    query = input("Give me the name:\n")

    if kind == "c":
        try:
            thing = Character(query)        # asks by itself if several characters match
        except CharacterError as e:
            print(e)
            return
    else:
        items = Item.search(query)
        if items == []:
            print("no item found")
            return
        elif len(items) == 1:
            thing = items[0]
        else:
            print("I found all of these items:")
            for i, j in enumerate(items):
                print(f"{i+1}: {j.name} {j.properties["Name"]}")
            try:
                index = int(input("Which one do you want the page for? (number):\n")) - 1
            except ValueError:
                print("That is not a number.")
                return
            if not 0 <= index < len(items):
                print("There is no item with that number.")
                return
            thing = items[index]

    print(Wikipage.create(thing))


if __name__ == "__main__":
    while True:
        generate_page()
        print("")