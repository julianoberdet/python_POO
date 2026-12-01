from rich import print
class Caneta:
    def __init__(self,cor = "azul"):
        escolha = ""
        match cor.lower().strip():
            case "azul":
                escolha = "[blue]"
            case "vermelho" | "vermelha":
                escolha = "[red]"
            case "verde":
                escolha = "[green]"
            case _:
                escolha = "[white]"
        self.cor = escolha
        self.tampada = True


    def escrever(self,msg):
        if self.tampada:
            print(f":prohibited: A {self.cor}caneta[/] está tampada!",end='')
        else:
            print(f"{self.cor}{msg}[/]",end='')


    def quebra_linha(self,qtd=1):
        print("\n" * qtd,end='')


    def tampar(self):
        self.tampada = True


    def destampar(self):
        self.tampada = False



c1 = Caneta("azul")
c2 = Caneta("vermelha")
c3 = Caneta("verde")

c1.destampar()
c2.destampar()
c3.destampar()

c1.escrever("Olá, tudo bem?")
c1.quebra_linha(2)
c2.escrever("Olá Gafanhoto! ")
c3.escrever("Vamos exercitar!")

c3.quebra_linha(5)
c1.escrever("Muito Obrigado!")
