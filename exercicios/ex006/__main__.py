from rich import inspect
from aluno import Aluno
from professor import Professor
from funcionario import Funcionario

def main():
    a1 = Aluno("José",17,"Informática","T01")
    a1.fazer_matricula()

    p1 = Professor("Samuel",37,"Biologia","Mestrado")
    p1.dar_aula()
    #inspect(p1,methods=True)

    f1 = Funcionario("Maria",27,"Secretária","Secretaria")
    f1.bater_ponto()
    #inspect(f1,methods=True)

if __name__ == "__main__":
    main()