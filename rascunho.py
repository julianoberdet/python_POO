from rich import print
from rich.panel import Panel
class ControleRemoto:
    volume_min:int = 1
    volume_max:int = 5
    canal_min:int = 1
    canal_max:int = 5

    def __init__(self,canal=2,volume=1):
        self.canal_atual = canal
        self.volume_atual = volume
        self.ligado:bool = False


    def liga_desliga(self):
        self.ligado = not self.ligado

    def volume_mais(self):
        if self.ligado:
            if self.volume_atual != ControleRemoto.volume_max:
                self.volume_atual += 1

    def volume_menos(self):
        if self.ligado:
            if self.volume_atual != ControleRemoto.volume_min:
                self.volume_atual -= 1

    def canal_mais(self):
        if self.ligado:
            if self.canal_atual == ControleRemoto.canal_max:
                self.canal_atual = ControleRemoto.canal_min
            else:
                self.canal_atual += 1

    def canal_menos(self):
        if self.ligado:
            if self.canal_atual == ControleRemoto.canal_min:
                self.canal_atual = ControleRemoto.canal_max
            else:
                self.canal_atual -= 1

    def exibir_tv(self):
        conteudo = ""
        if not self.ligado:
            conteudo += f":prohibited: [red] A TV está Desligada![/]"
        else:
            conteudo += "CANAL   = "
            for canal in range(ControleRemoto.canal_min,ControleRemoto.canal_max+1):
                if canal == self.canal_atual:
                    conteudo += f"  [green on green]{canal}[/]"
                else:
                    conteudo += f"  {canal}"
            conteudo += "\nVOLUME  = "
            for volume in range(ControleRemoto.volume_min,ControleRemoto.volume_max+1):
                if volume <= self.volume_atual:
                    conteudo += "[white on cyan] [/]"
                else:
                    conteudo += "[white on white] [/]"
        painel = Panel(conteudo,title="[ TV ]",width=45,style="yellow")
        print(painel)

tv = ControleRemoto()
while True:
    tv.exibir_tv()
    comando = str(input(f"< CH{tv.canal_atual} >   - VOL{tv.volume_atual} +  "))
    match comando:
        case '0':
            break
        case '@':
            tv.liga_desliga()
        case '<':
            tv.canal_menos()
        case '>':
            tv.canal_mais()
        case '-':
            tv.volume_menos()
        case '+':
            tv.volume_mais()
    print('\n' * 10)