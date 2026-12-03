from abc import ABC,abstractmethod
class Transporte(ABC):
    def __init__(self,distancia):
        self.distancia = distancia

    @abstractmethod
    def calc_frete(self):
        pass


class Moto(Transporte):
    def __init__(self,distancia):
        super().__init__(distancia)
        self.fator = 0.50

    def calc_frete(self):
        calculo = self.fator * self.distancia
        return f"R${calculo:.2f}"


class Caminhao(Transporte):
    def __init__(self,distancia):
        super().__init__(distancia)
        self.fator = 1.20

    def calc_frete(self):
        if self.distancia_min():
            calculo = self.fator * self.distancia
            return f"R${calculo:.2f}"
        else:
            return f"Raio minimo de 50km"

    def distancia_min(self):
        return True if self.distancia >= 50 else False


class Drone(Transporte):
    def __init__(self,distancia):
        super().__init__(distancia)
        self.fator = 9.50

    def calc_frete(self):
        if self.distancia_max():
            calculo = self.fator * self.distancia
            return f"R${calculo:.2f}"
        else:
            return "O Raio Máximo é de 10Km"

    def distancia_max(self):
        return True if self.distancia <= 10 else False