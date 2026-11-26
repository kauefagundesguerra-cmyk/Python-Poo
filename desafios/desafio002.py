from rich.panel import Panel
from rich import print
class Products:
    def __init__(self,prod,price):
        self.product = prod
        self.value = price
    def etiqueta(self):
        panel = Panel.fit(f'------------{self.product}--------------\n\nValor: R$ {self.value:,.2f}',title="Etiqueta")
        return panel
p1 = Products("Iphone 18 Pro Max",20_000)
print(p1.etiqueta())
p2 = Products("Geladeira Electrolux",1_800)
print(p2.etiqueta())






