from rich import print
from rich.panel import Panel
class Churras:
    def __init__(self,title,qtd_p):
        self.title = title
        self.qtd_p = qtd_p
    def analisar(self):
        #consumo padrão = 400g por pessoa
        #preço da carne = 82,40 o kg
        qtd_meat = 400 * self.qtd_p / 1000
        cost_tot = qtd_meat * 82.40
        cost_pessoa = cost_tot / self.qtd_p
        panel = Panel.fit(f'A Quantidade de Carne necessária para o {self.title} é de {qtd_meat:.0f} KG\n O custo Total será de R${cost_tot:.2F}\n E o Custo por Pessoa Será de {cost_pessoa}')
        return panel
c1 = Churras("Churras top",15)
print(c1.analisar())