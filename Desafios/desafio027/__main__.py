from personagem_rpg import *
from time import sleep

def main():
    p1 = Guerreiro("Kratos",2000)
    p2 = Mago("Merlin",3000)
    p1.atacar(p2,200)
    sleep(1)
    p2.atacar(p1,200)
    sleep(1)
    p2.curar()
    sleep(1)
    p1.curar()


if __name__ == "__main__":
    main()