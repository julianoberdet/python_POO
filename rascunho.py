from rich import print
from rich.panel import Panel

class ControleRemoto:
    canalmin:int = 1
    canalmax:int = 5
    volumemin:int = 1
    volumemax:int = 5
    def __init__(self,canal = 2,volume = 2):
        self.canal_atual:int = canal
        self.volume_atual:int = volume
        self.tv_ligada:bool = False

    def liga_desliga(self):
        self.tv_ligada = not self.tv_ligada

    def avancar_canal(self):
        if self.tv_ligada:
            if self.canal_atual < ControleRemoto.canalmax:
                self.canal_atual += 1
            else:
                self.canal_atual = ControleRemoto.canalmin

    def voltar_canal(self):
        if self.tv_ligada:
            if self.canal_atual > ControleRemoto.canalmin:
                self.canal_atual -= 1
            else:
                self.canal_atual = ControleRemoto.canalmax


    def aumentar_volume(self):
        if self.tv_ligada:
            if self.volume_atual != ControleRemoto.volumemax:
                self.volume_atual += 1


    def diminuir_volume(self):
        if self.tv_ligada:
            if self.volume_atual != ControleRemoto.volumemin:
                self.volume_atual -= 1


    def mostrar_tv(self):
        conteudo = ""
        if self.tv_ligada:
            conteudo = "CANAL  ="
            for canal in range(ControleRemoto.canalmin,ControleRemoto.canalmax+1):
                if canal == self.canal_atual:
                    conteudo += f" [yellow on yellow]{canal}[/] "
                else:
                    conteudo += f" {canal} "

            conteudo += "\nVOLUME = "
            for volume in range(ControleRemoto.volumemin,ControleRemoto.volumemax+1):
                if volume <= self.volume_atual:
                    conteudo += f"[white on cyan] [/]"
                else:
                    conteudo += f"[white on white] [/]"
        else:
            conteudo += "        [red]A tv está desligada[/]"
        painel = Panel(conteudo, title="[ TV ]", width=40)
        print(painel)


tv = ControleRemoto()
while True:
    tv.mostrar_tv()
    escolha = str(input(f"< CH{tv.canal_atual} >  - VOL{tv.volume_atual} +  "))
    match escolha:
        case "0":
            break
        case "@":
            tv.liga_desliga()
        case "<":
            tv.voltar_canal()
        case ">":
            tv.avancar_canal()
        case "-":
            tv.diminuir_volume()
        case "+":
            tv.aumentar_volume()
    print('\n' * 10)
