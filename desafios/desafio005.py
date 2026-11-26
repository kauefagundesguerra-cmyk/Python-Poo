from rich import print
blocked = "[red]A caneta não pode ser usada , está Tampada"
class ColorPen:
    def __init__(self,color='',state='Block'):
        colors = {
            "white" : '[white]',
            "red" : '[red]',
            "blue" : '[blue]',
            "gray" : '[gray]',
            "green" : '[green]'
        }
        self.state = state
        self.color = color
        for ccolor in colors.values():
            if self.color == ccolor:
                self.color = ccolor

    def unpack(self):
        self.state = 'Open'

    def write(self,text):
        if self.state == 'Open':
            print(f'[{self.color}] {text} [/{self.color}]')
        else:
            print(blocked)

    def breakline(self,qtdbreak = 0):
        totbreak = qtdbreak * '\n'
        print(totbreak)


c1 = ColorPen('darkblue')
c1.unpack()
c1.write("Welcome to the jungle")
c1.breakline(qtdbreak=1)

c2 = ColorPen('yellow')
c2.write("Back to Unpack This")










