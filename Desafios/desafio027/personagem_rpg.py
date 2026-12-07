from abc import ABC, abstractmethod
from rich import print
from rich.panel import Panel
import random
class Personagem(ABC):
    def __init__(self,nome,vida):
        self.nome = nome
        self.vida = vida
        self.golpes = []

    def atacar(self,alvo,forca =100):
        if self.vida > 0 and alvo.vida > 0:
            golpe = self.golpes[random.randrange(0,len(self.golpes))]
            print(f"[green]{self.nome}[/]({self.vida}) atacou [red bold]{alvo.nome}[/]({alvo.vida}) com um"
                  f" [blue]{golpe}[/] de força {forca}")
            alvo.receber_dano(forca)
            if alvo.vida <= 0:
                painel = Panel(f"[red bold]{alvo.nome} morreu[/]",width=20,style="red")
                print(painel)


    def receber_dano(self,dano):
        fator = random.randint(0,dano)
        self.vida -= fator
        if self.vida < 0:
            self.vida = 0
        print(f"[red bold]{self.nome}[/] recebeu [red]dano de {fator}[/]")

    @abstractmethod
    def curar(self):
        pass


class Guerreiro(Personagem):
    def __init__(self,nome,vida):
        super().__init__(nome,vida)
        self.golpes = ["Soco","Golpe de Machado","Pulo giratório"]

    def curar(self):
        if self.vida > 0:
            fator = random.randint(0,100)
            self.vida += fator
            print(f"[blue]{self.nome}[/] enrolou uma atadura nos ferimentos e [green]recuperou {fator} de vida[/]")


class Mago(Personagem):
    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Bola de Fogo", "Raio de Luz", "Mágia Estática"]

    def curar(self):
        if self.vida > 0:
            fator = random.randint(0, 100)
            self.vida += fator
            print(f"[blue]{self.nome}[/] fez uma Magia de cura e [green]recuperou {fator} de vida[/]")