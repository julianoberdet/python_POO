from transportes import *
from rich import print
from rich.table import Table

def main():
    dist = 50

    viagem = [Moto(dist),Caminhao(dist),Drone(dist)]

    tabela = Table(title="Tabela de Preços",width=60)
    tabela.add_column("Distância",justify="left")
    tabela.add_column("Tipo",justify="left")
    tabela.add_column("Frete",justify="left")
    for item in viagem:
        tabela.add_row(f"{dist}km",f"{type(item).__name__}",f"{item.calc_frete()}")
    print(tabela)

if __name__ == "__main__":
    main()