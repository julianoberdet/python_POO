from transportes import *
from rich import print
from rich.table import Table

def main():
    dist = 100

    viagem = [Moto(dist),Caminhao(dist),Drone(dist)]

    tabela = Table(title="Tabela de Preços",width=60)
    tabela.add_column("Distância",justify="left")
    tabela.add_column("Tipo",justify="left")
    tabela.add_column("Frete",justify="left")
    for c in viagem:
        tabela.add_row(f"{dist}km",f"{type(c).__name__}",f"{c.calc_frete()}")
    print(tabela)

if __name__ == "__main__":
    main()