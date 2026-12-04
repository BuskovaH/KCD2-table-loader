#from helpers import Table
#from infoboxes import *
import textwrap

class Wikipage:
    def __init__(self, thing):
        contents = []

        static_article_head = f"\'\'\'\\{{{{PAGENAME}}}}\'\'\'"
        static_gallery_head = textwrap.dedent('''\
            ==Gallery==
            {{Expand}}
            <gallery>''')
        static_gallery_tail = "</gallery>"

        contents.append(static_article_head)
        contents.append(static_gallery_head)
        contents.append(static_gallery_tail)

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
        return(lines)

class wikipage_item(Wikipage):
    def body(self, item):
        lines = []
        return(lines)

if __name__ == "__main__":
    w=Wikipage()