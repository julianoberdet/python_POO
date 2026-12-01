from rich import print
class Caneta:
    def __init__(self,cor):
        self.cor = cor
        self.tampada = True


    def destampar(self):
        self.tampada = False


    def tampar(self):
        self.tampada = True


    def escrever(self,msg):
        if not self.tampada:
            if self.cor == "azul":
                print(f"[blue]{msg}[/]",end='')
            elif self.cor == "vermelho" or "vermelha":
                print(f"[red]{msg}[/]",end='')
            elif self.cor == "verde":
                print(f"[green]{msg}[/]",end='')
            else:
                print(f"[white]{msg}[/]",end='')
        else:
            print(f":prohibited:A caneta está tampada! ",end='')


    def quebra_linha(self,qtd):
        print("\n" * qtd)


c1 = Caneta("azul")
c2 = Caneta("vermelho")
c3 = Caneta("verde")

c1.destampar()
c2.destampar()

c1.escrever("Olá, tudo bem? ")
c1.quebra_linha(2)
c2.escrever("Olá Aluno! ")
c3.escrever("Vamos exercitar! ")