#from helpers import Table
#from infoboxes import *
import textwrap

class Wikipage:
    def __init__(self, thing):
        contents = []

        static_gallery = textwrap.dedent('''\
            ==Gallery==
            {{Expand}}
            <gallery>
            </gallery>''')
        static_article_tail = textwrap.dedent('''\
            ==Other languages==
            {{Localization}}''')

        contents.append(static_gallery)
        contents.append(static_article_tail)

        for i in contents:
            print(i)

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
        lines.append("}}")
        return "\n".join(lines)

class wikipage_character(Wikipage):
    def body(self, character):
        lines = []
        lines.append(f"\'\'\'\\{{{{PAGENAME}}}}\'\'\' is a minor character in {{KCD2}}.")
        lines.append(textwrap.dedent('''\
            ==Biography==
            {{Expand}}
            ===Associated quests===
            {{Expand}}
            ==Inventory==
            {{Expand}}
            '''))
        return(lines)

class wikipage_item(Wikipage):
    def body(self, item):
        lines = []
        return(lines)

class wikipage_general(Wikipage):
    def body(self, thing):
        lines = []
        return(lines)   

if __name__ == "__main__":
    w=Wikipage()