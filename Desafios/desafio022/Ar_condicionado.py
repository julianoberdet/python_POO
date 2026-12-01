from rich import print
from rich.panel import Panel
class ArCondicionado:
    temperatura_min:int = 16
    temperatura_max:int = 30
    velocidade_min:int = 1
    velocidade_max:int = 3

    def __init__(self,temperatura=24,modo="frio",velocidade=1):
        self.modo_atual:str = modo
        self.velocidade_atual:int = velocidade
        self.temperatura_atual:int = temperatura
        self.ligado:bool = False


    def ligado_desligado(self):
        self.ligado = not self.ligado


    def aumentar_temperatura(self):
        if self.ligado:
            if self.temperatura_atual != ArCondicionado.temperatura_max:
                self.temperatura_atual += 1


    def diminuir_temperatura(self):
        if self.ligado:
            if self.temperatura_atual != ArCondicionado.temperatura_min:
                self.temperatura_atual -= 1


    def mudar_modo(self):
        if self.ligado:
            match self.modo_atual:
                case "frio":
                    self.modo_atual = "quente"
                case "quente":
                    self.modo_atual = "ventilador"
                case "ventilador":
                    self.modo_atual = "frio"


    def aumentar_velocidade(self):
        if self.ligado:
            if self.velocidade_atual == ArCondicionado.velocidade_max:
                self.velocidade_atual = ArCondicionado.velocidade_min
            else:
                self.velocidade_atual += 1


    def diminuir_velocidade(self):
        if self.ligado:
            if self.velocidade_atual == ArCondicionado.velocidade_min:
                self.velocidade_atual = ArCondicionado.velocidade_max
            else:
                self.velocidade_atual -= 1


    def Mostrar_arCondicionado(self):
        conteudo = ""
        if not self.ligado:
            conteudo += f":prohibited:[red]O Ar Condicionado está desligado, para ligar aperte @[/]"
        else:
            conteudo += f"TEMPERATURA ="
            for temp in range(ArCondicionado.temperatura_min,ArCondicionado.temperatura_max+1):
                if temp == self.temperatura_atual:
                    conteudo += f"[black on green] {temp}[/]"
                else:
                    conteudo += f" {temp}"
            conteudo += f"\nMODO = "
            conteudo += self.modo_atual
            conteudo += f"\nVELOCIDADE = "
            for v in range(ArCondicionado.velocidade_min,ArCondicionado.velocidade_max+1):
                if v <= self.velocidade_atual:
                    conteudo += f"[black on green]  {v}  [/]"
                else:
                    conteudo += f"[black on white]  {v}  [/]"

        painel = Panel(conteudo,title="Ar Condicionado",width=62)
        print(painel)


ar = ArCondicionado()
while True:
    print('\n' * 3)
    ar.Mostrar_arCondicionado()
    comando = str(input(f"- {ar.temperatura_atual}º +  < Modo {ar.modo_atual} >  <- Velocidade{ar.velocidade_atual} -> "))
    match comando:
        case '0':
            break
        case '@':
            ar.ligado_desligado()
        case '-':
            ar.diminuir_temperatura()
        case '+':
            ar.aumentar_temperatura()
        case '<' | '>':
            ar.mudar_modo()
        case '<-':
            ar.diminuir_velocidade()
        case '->':
            ar.aumentar_velocidade()
    print("\n" * 10)