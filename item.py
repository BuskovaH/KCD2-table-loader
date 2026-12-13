from helpers import Table, Localization
from config import *

#Saint Sudivoy and the Miracle of the Purse and some other documents are not found when searched by their english name. Why?

class Item:
    """One item: one row of item.xml plus its English name and description.

    this is only to be used when dealing with an item separately,
    not as part of a character's inventory.
    why? because I like my SSD that's why.

    Don't call Item(...) yourself. Use Item.search(query), which returns a
    list with one Item for every row that matches:

        for i in Item.search("sword"):
            print(i)
    """

    FIELDS = ("name", "description", "properties", "contents")

    # The two tables are loaded once, the first time they're needed, and
    # shared by every Item and every search, so 20 hits don't mean 20 loads.
    full_item_table = None
    localization_table = None

    @classmethod
    def load_tables(cls):
        if cls.full_item_table is None:
            table = Table()
            for path in ITEM:                       # ITEM is a list of files
                table.append(ROOT + path)           # their rows are added in list order
            localization = Localization().load(ROOT + LOCALIZATION_ITEMS)
            cls.full_item_table = table             # set only once everything has loaded
            cls.localization_table = Localization().load(ROOT + LOCALIZATION_ITEMS)

    @classmethod
    def search(cls, query):
        """List of Items, one per matching row (empty list if nothing matches)."""
        cls.load_tables()
        items = []
        for row in cls.table_search(query):
            items.append(cls(row))
        return items

    def __init__(self, row):
        """`row` is one row (a dict) of item.xml, as found by table_search."""
        self.load_tables()
        self.properties = row
        self.name = self.localization_table.get(row.get('UIName'), 1, default="Mystery bag")
        self.description = self.localization_table.get(row.get('UIInfo'), 1)
        self.category = row.get('_tag')
        self.fetch_contents_if_document()  

    @classmethod
    def table_search(cls, query):
        result = cls.full_item_table.search(query)
        if result == []:
            localization_query = []
            for key in cls.localization_table:
                text = cls.localization_table.get(key, 1, "")
                if query.casefold() in text.casefold() and "ui_nm_" in key:
                    localization_query.append(key[6:])
            for name in localization_query:
                for row in cls.full_item_table.search(name):
                    if row not in result:                 # no row twice
                        result.append(row)
        return result

    def fetch_contents_if_document(self):
        self.contents = ""
        if "DocumentContent" in self.properties.keys():
            try:
                self.parts = self.properties["DocumentContent"][0]["Parts"].split()
                for part in self.parts:
                    self.contents += (self.localization_table.get(part,1))
            except KeyError:
                pass
        newline = ["<paragraph>", "</paragraph>", "<br>", "</br>", "<newpage/>"] 
        ignored = ["<inc>","</inc>"] #inc je litera, <accent> je červená
        bold = ["<heading>", "</heading>", "<title>", "</title>", "<accent>", "</accent>"]
        heading = ["<subtitle>", "</subtitle>"]
        for i in newline:
            self.contents = self.contents.replace(i, "\n")
        for i in ignored:
            self.contents = self.contents.replace(i, "")
        for i in bold:
            self.contents = self.contents.replace(i,"'''")
        for i in heading:
            self.contents = self.contents.replace(i, "===")
        
    def to_dict(self):
        d = {}
        for key in self.FIELDS:
            value = getattr(self, key)
            if value is not None:
                d[key] = value
        return d

    def __repr__(self):
        parts = []
        for key, value in self.to_dict().items():
            parts.append(f"    {key}={value!r}")
        return "Item(\n" + ",\n".join(parts) + "\n)"

    #t = Table().load(ROOT + "Data/Tables.pak/Libs/Tables/Item/item.xml")
    #t[0]                      # {'_tag': 'Armor', 'DefenseStab': '2', ..., 'Name': 'Cap01_m04_C'}
    #t.where(_tag="Food")      # every <Food .../> row
    #t.drop(_tag="Armor")      # remove a whole category

def lookup_item():
    from printers import Infobox
    """Ask for an item name or id, print what is found and offer an infobox."""
    items = Item.search(input("Give me the item name or id:\n"))
    if items == []:
        print("no item found")
    else:
        print(len(items), "item(s) found")
        for i in items:
            print(i)
        wants_infobox_switch = input("Do you want to generate an infobox? y/n\n")
        if wants_infobox_switch == "y" and len(items) == 1:
            index = 0
            infobox = Infobox.create(items[index])
            print(infobox)
        elif wants_infobox_switch == "y":
            print("I found all of these items:")
            for i, j in enumerate(items):
                print(f"{i+1}: {j.name} {j.properties["Name"]}")
            index = int(input("Which one do you want to generate the infobox for? (number):\n")) - 1
            infobox = Infobox.create(items[index])
            print(infobox)

if __name__ == "__main__":
    from item import lookup_item
    lookup_item()