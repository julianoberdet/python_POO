from classes_rascunho import *
def main():
    p1 = Guerreiro("Kratos",3000)
    p2 = Mago("Mestre dos Magos",3500)
    p1.atacar(p2,2000)
    p2.curar()
    p2.atacar(p1,2000)
    p1.curar()
    p1.atacar(p2,1000)

if __name__ == "__main__":
    main()