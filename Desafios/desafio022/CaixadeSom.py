from rich import print
from rich.panel import Panel
class CaixaDeSom:
    volume_min:int = 0
    volume_max:int = 10

    def __init__(self,volume=5,indice=0):
        self.volume_atual:int = volume
        self.musica_atual:int = indice
        self.ligado:bool = False
        self.lista_musicas = [
            {"Nome":"Calor da Hora","Artista":"Papas da Língua"},
            {"Nome":"Zóio de Lula","Artista":"Charlie Brown JR"},
            {"Nome":"Ainda Gosto Dela","Artista":"Skank"},
            {"Nome":"Graffiti","Artista":"Vera Loca"}
        ]


    def liga_desliga(self):
        self.ligado = not self.ligado


    def aumenta_volume(self):
        if self.ligado:
            if self.volume_atual != CaixaDeSom.volume_max:
                self.volume_atual += 1


    def diminuir_volume(self):
        if self.ligado:
            if self.volume_atual != CaixaDeSom.volume_min:
                self.volume_atual -= 1


    def avancar_musica(self):
        if self.ligado:
            if self.musica_atual == len(self.lista_musicas)-1:
                self.musica_atual = 0
            else:
                self.musica_atual += 1


    def voltar_musica(self):
        if self.ligado:
            if self.musica_atual == 0:
                self.musica_atual = len(self.lista_musicas)-1
            else:
                self.musica_atual -= 1


    def mostrar_layout(self):
        conteudo = ""
        if not self.ligado:
            conteudo += f"[red] A Caixa está desligada, aperte @ para ligar[/]"
        else:
            conteudo += "Música Tocando: "
            musica = self.lista_musicas[self.musica_atual]
            conteudo += f":musical_note: {musica['Nome']} - {musica['Artista']}"
            conteudo += f"\nVolume: :speaker:"
            for vol in range(CaixaDeSom.volume_min,CaixaDeSom.volume_max+1):
                if vol <= self.volume_atual:
                    conteudo += f"[white on green]   [/]"
                else:
                    conteudo += f"[white on white]   [/]"
            conteudo += f":speaker_high_volume:"

        painel = Panel(conteudo,title="Caixa JBL",style="green on black",width=70)
        print(painel)


radio = CaixaDeSom()
while True:
    radio.mostrar_layout()
    musica = str(input(f"< Trocar música > - {radio.volume_atual} +"))
    match musica:
        case "0":
            break
        case "@":
            radio.liga_desliga()
        case "-":
            radio.diminuir_volume()
        case "+":
            radio.aumenta_volume()
        case "<":
            radio.voltar_musica()
        case ">":
            radio.avancar_musica()
    print("\n" * 10)