from abc import ABC,abstractmethod
class BebidaQuente(ABC):
    def __init__(self):
        pass

    def preparar(self):
        print("--- Iniciando de Preparo ---")
        print(f"1. {self.ferver_agua()}")
        print(f"2. {self.misturar()}")
        print(f"3. {self.servir()}")
        print("--- Bebida Pronta ---")



    def ferver_agua(self):
        return "Fervendo água a 100 graus Celsius"

    @abstractmethod
    def misturar(self):
        pass

    @abstractmethod
    def servir(self):
        pass


class Leite(BebidaQuente):
    def misturar(self):
        return "Passando vapor pressurizado pelo bico do leite"

    def servir(self):
        return "Servindo na caneca grande, já com café"


class Cafe(BebidaQuente):
    def misturar(self):
        return "Passando água pressurizado pelo pó de café moido"

    def servir(self):
        return "Servindo em xícara pequena"


class Cha(BebidaQuente):
    def misturar(self):
        return "Mergulhando o sachê de ervas na água"

    def servir(self):
        return "Servindo na Caneca de porcelana com limão"
