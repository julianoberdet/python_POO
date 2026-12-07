from abc import ABC, abstractmethod
class Personagem(ABC):
    def __init__(self,nome,vida):
        self.nome = nome
        self.vida = vida

    def atacar(self,__class__,forca):
        self.forca = forca


    def receber_dano(self):
        pass

    @abstractmethod
    def curar(self):
        pass


class Guerreiro(Personagem):
    def __init__(self,nome,vida):
        super().__init__(nome,vida)

    def curar(self):
        pass


class Mago(Personagem):
    def __init__(self,nome,vida):
        super().__init__(nome,vida)

    def curar(self):
        pass