class Vendedor():
    def __init__(self,nome):
        self.nome=nome 
        self.vendas=0
    def vendeu(self,vendas):
        self.vendas=vendas
    def bateu_meta(self,meta):
        if self.vendas >= meta:
            print(self.nome,"Bateu a meta")
        else:
            print(self.nome,"Não bateu a meta")


vendedor1=Vendedor("Marlon")
print(vendedor1)
vendedor1.vendeu(500)
vendedor1.bateu_meta(550)