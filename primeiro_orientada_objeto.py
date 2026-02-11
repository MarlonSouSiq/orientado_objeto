# class Pessoa:
#     def __init__(self, nome, idade):
#         self.nome = nome
#         self.idade = idade

#     def apresentar(self):
#         print(f"Olá! Meu nome é {self.nome} e eu tenho {self.idade} anos.")


# # Criando objetos (instâncias da classe Pessoa)
# p1 = Pessoa("Marlon", 30)
# p2 = Pessoa("Ana", 25)

# # Chamando métodos
# p1.apresentar()
# p2.apresentar()

import pandas as pd

class CsvProcessor:
    def __init__(self,file_path):
        self.file_path=file_path
        self.df=None
        self.df_filtrado=None

    def carregar_csv(self):
        self.df=pd.read_csv(self.file_path)

    def filtrar_por_coluna(self,coluna, atributo):
        self.df_filtrado=self.df[self.df[coluna] == atributo]
        return self.df_filtrado
    def sub_filtro(self, coluna,atributo):
        return self.df_filtrado[self.df[coluna] == atributo]


arquivo_csv='./exemplo.csv'
filtro='estado'
limite='SP'

arquivo_CSV=CsvProcessor(arquivo_csv)
arquivo_CSV.carregar_csv()
print(arquivo_CSV.filtrar_por_coluna(filtro,limite))
print(arquivo_CSV.sub_filtro('preço','10,50'))