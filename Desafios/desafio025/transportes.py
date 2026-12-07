from abc import ABC,abstractmethod
class Transporte(ABC):
    def __init__(self,distancia):
        self.distancia = distancia
        self.frete = 0

    @abstractmethod
    def calc_frete(self):
        pass


class Moto(Transporte):
    fator = 0.50
    def __init__(self,distancia):
        super().__init__(distancia)

    def calc_frete(self):
        self.frete = Moto.fator * self.distancia
        return f"R${self.frete:.2f}"


class Caminhao(Transporte):
    fator = 1.20
    def __init__(self,distancia):
        super().__init__(distancia)

    def calc_frete(self):
        if self.distancia < 50:
            return f"Raio minimo de 50km"
        else:
            self.frete = Caminhao.fator * self.distancia
            return f"R${self.frete:.2f}"


class Drone(Transporte):
    fator = 9.50
    def __init__(self,distancia):
        super().__init__(distancia)

    def calc_frete(self):
        if self.distancia > 10:
            return "O Raio Máximo é de 10Km"
        else:
            self.frete = Drone.fator * self.distancia
            return f"R${self.frete:.2f}"
