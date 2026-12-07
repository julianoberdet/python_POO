from abc import ABC, abstractmethod
from rich.panel import Panel
from rich import print
class Funcionario(ABC):
    sal_min = 1621.00
    desconto_inss = 7.5
    def __init__(self,nome = None):
        self.nome = nome
        self.salario = 0
        self.sal_bruto = 0

    def analisar_salario(self):
        quantidade = self.salario / Funcionario.sal_min
        conteudo = f"O salário de [blue bold]{self.nome}[/] ([magenta]{type(self).__name__}[/]) é de"
        conteudo += f" [green]R${self.salario:.2f}[/] e corresponde a [yellow]{quantidade:.1f} salários minimos[/]"
        painel = Panel(conteudo,title="Análise de Salário",width=50)
        print(painel)

    @abstractmethod
    def calc_sal(self):
        pass


class FuncionarioHorista(Funcionario):
    def __init__(self,nome,valor_hora = 7.37,qtd_horas = 220):
        super().__init__(nome)
        self.valor_hora = valor_hora
        self.qtd_horas = qtd_horas

    def calc_sal(self):
        self.sal_bruto = self.valor_hora * self.qtd_horas
        self.salario = self.sal_bruto - (self.sal_bruto * Funcionario.desconto_inss / 100)
        return self.salario


class FuncionarioMensalista(Funcionario):
    def __init__(self,nome,salario_bruto = Funcionario.sal_min):
        super().__init__(nome)
        self.sal_bruto = salario_bruto

    def calc_sal(self):
        self.salario = self.sal_bruto - (self.sal_bruto * Funcionario.desconto_inss / 100)
        return self.salario