from abc import ABC, abstractmethod
from rich import print
from rich.panel import Panel
import random

class Personagem(ABC):
    def __init__(self,nome,vida):
        self.nome = nome
        self.vida = vida
        self.golpes = []

    def atacar(self,alvo,forca):
        golpe = self.golpes[random.randrange(0,len(self.golpes))]
        if self.vida > 0 and alvo.vida > 0:
            print(f"[blue]{self.nome}[/]({self.vida}) atacou [red]{alvo.nome}[/]({alvo.vida}) com um golpe de "
                  f"[green]{golpe}[/] com {forca} de força")
            alvo.receber_dano(forca)
            if alvo.vida <= 0:
                painel = Panel(f"[red]{alvo.nome} morreu[/]",width=30)
                print(painel)



    def receber_dano(self,dano):
        fator = random.randint(0, dano)
        self.vida -= fator
        if self.vida < 0:
            self.vida = 0
        print(f"[red]{self.nome}[/] recebeu [red]dano de {fator}[/]")



    @abstractmethod
    def curar(self):
        pass


class Guerreiro(Personagem):
    def __init__(self,nome,vida):
        super().__init__(nome,vida)
        self.golpes = ["Golpe de Machado","Soco","Pulo Giratório"]

    def curar(self):
        if self.vida > 0:
            cura = random.randint(0,100)
            self.vida += cura
            print(f"[blue]{self.nome}[/] atou uma atadura nos ferimentos e [green]recuperou {cura} de vida[/]")


class Mago(Personagem):
    def __init__(self,nome,vida):
        super().__init__(nome,vida)
        self.golpes = ["Bola de Fogo","Raio de Luz","Golpe de Espada"]

    def curar(self):
        if self.vida > 0:
            cura = random.randint(0, 100)
            self.vida += cura
            print(f"[blue]{self.nome}[/] fez uma poção de energia e [green]recuperou {cura} de vida[/]")

