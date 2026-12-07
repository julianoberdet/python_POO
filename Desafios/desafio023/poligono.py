from abc import ABC, abstractmethod
from rich.panel import Panel
from rich import print
import math
class Poligono(ABC):
    def __init__(self,qtd_lados):
        self.qtd_lados = qtd_lados

    def mostrar_painel(self):
        conteudo = f"[green bold]Perimetro = {self.perimetro():.1f}"
        conteudo += f"\nArea = {self.area():.1f}[/]"
        painel = Panel(conteudo, title=f"[blue]{type(self).__name__}[/]", width=30, style="cyan bold")
        print(painel)

    @abstractmethod
    def perimetro(self):
        pass

    @abstractmethod
    def area(self):
        pass


class Quadrado(Poligono):
    def __init__(self,lado):
        super().__init__(4)
        self.lado = lado

    def perimetro(self):
        return self.qtd_lados * self.lado

    def area(self):
        return self.lado ** 2


class Circulo(Poligono):
    def __init__(self,raio):
        super().__init__(0)
        self.raio = raio

    def perimetro(self):
        return 2 * math.pi * self.raio

    def area(self):
        return math.pi * self.raio ** 2
