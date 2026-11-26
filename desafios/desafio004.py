from rich.panel import Panel
from rich import print
class livro:
    def __init__(self,l_name,tot_pg):
        self.l_name = l_name
        self.tot_pg = tot_pg
    def avancar_pg(self,qtd_av):
        cont_pg = 0
        print(f"Você esta na Página 1 do livro {self.l_name}")
        qtd_p_av = int(input("Quanto deseja avançar?: "))
        cont_pg += qtd_p_av
        print(f'Você esta na Página {cont_pg} do livro')
        if qtd_p_av > self.tot_pg or cont_pg > self.tot_pg:
            return f"Você Chegou ao Fim do Livro {self.l_name}"
        for i in range(1,self.tot_pg,qtd_p_av):
            while i < self.tot_pg:
                qtd_p_av = int(input("Quanto deseja avançar?: "))
                cont_pg += qtd_p_av
                print(f'Você esta na Página {cont_pg} do livro')
                if qtd_p_av >= self.tot_pg or cont_pg >= self.tot_pg:
                    return f"Você Chegou ao Fim do Livro {self.l_name}"

l1 = livro("Como Fazer amigos e influenciar pessoas",30)
print(l1.avancar_pg(20))