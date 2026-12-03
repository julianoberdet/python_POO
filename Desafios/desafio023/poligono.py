from abc import ABC, abstractmethod
from rich.panel import Panel
from rich.console import Console
import math
class Poligono(ABC):
    def __init__(self,qtd_lados):
        self.qtd_lados = qtd_lados


    @abstractmethod
    def perimetro(self):
        pass

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def mostrar_painel(self):
        pass


class Quadrado(Poligono):
    def __init__(self,lado):
        super().__init__(4)
        self.lado = lado

    def perimetro(self):
        calc = self.qtd_lados * self.lado
        return calc

    def area(self):
        calc = self.lado * self.lado
        return calc

    def mostrar_painel(self):
        conteudo = f"Perimetro = {self.perimetro():.1f}"
        conteudo += f"\nArea = {self.area():.1f}"
        painel = Panel(conteudo,title="Quadrado",width=30,style="green bold")
        console = Console()
        console.print(painel)


class Circulo(Poligono):
    def __init__(self,raio):
        super().__init__(0)
        self.raio = raio


    def perimetro(self):
        p = 2 * math.pi * self.raio
        return p

    def area(self):
        r = math.pi * (self.raio * self.raio)
        return r

    def mostrar_painel(self):
        conteudo = f"Perimetro = {self.perimetro():.1f}"
        conteudo += f"\nArea = {self.area():.1f}"
        painel = Panel(conteudo, title="Circulo", width=30, style="cyan bold")
        console = Console()
        console.print(painel)
