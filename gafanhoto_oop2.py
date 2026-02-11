# declaração de classe
class Gafanhoto:
    def __init__(self,n="",i=0): #Método Construtor
        #atributos de instancia
        self.nome=n
        self.idade=i
    #metodos de instancia

    def aniversario(self):
        self.idade=self.idade +1


    def __str__(self): #dunder method
        return f"{self.nome} é Gafanhoto(a) e tem {self.idade} anos de idade."
    
    def __getstate__(self): #dunder method
        return f"Estado: Nome ={self.nome} ;idade={self.idade}"
    
    #def mensagem(self):
    #    return f"{self.nome} é Gafanhoto(a) e tem {self.idade} anos de idade."
    
#declaração de objetos

g1=Gafanhoto("Marlon",20)  # g1 é o objeto dea classe gafanhoto
print(g1)
print(g1.__dict__)  # __dict = atributo"
print(g1.__getstate__())   # getstate - Metodo
print(g1.__class__)
# g1.nome="Marlon"  # sem parentese é um atributo, com parentese é um metodo
# g1.idade=20

# g1.nome="Marlon"  # sem parentese é um atributo, com parentese é um metodo
# g1.idade=20

# print(g1.mensagem())

# g2=Gafanhoto("Maria",17)    # outra instancia
# g2.aniversario()
# print(g2.mensagem())

