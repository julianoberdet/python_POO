from abc import ABC, abstractmethod
from rich.panel import Panel
from rich.console import Console
class Funcionario(ABC):
    sal_min = 1612.00
    INSS = 7.5
    def __init__(self,nome):
        self.nome = nome


    def analisar_salario(self):
        quantidade = self.calc_sal() / Funcionario.sal_min
        conteudo = f"O salário de [blue bold]{self.nome}[/] ([purple]{type(self).__name__}[/]) é de"
        conteudo += f" [green]R${self.calc_sal():.2f}[/] e corresponde a [yellow]{quantidade:.1f} salários minimos[/]"
        painel = Panel(conteudo,title="Análise de Salário",width=48)
        console = Console()
        console.print(painel)


    @abstractmethod
    def calc_sal(self):
        pass

class FuncionarioHorista(Funcionario):
    def __init__(self,nome,valor_hora,qtd_horas):
        super().__init__(nome)
        self.valor_hora = valor_hora
        self.qtd_horas = qtd_horas

    def calc_sal(self):
        bruto = self.valor_hora * self.qtd_horas
        liquido = bruto - (bruto * Funcionario.INSS / 100)
        return liquido


class FuncionarioMensalista(Funcionario):
    def __init__(self,nome,salario_bruto):
        super().__init__(nome)
        self.sal_bruto = salario_bruto

    def calc_sal(self):
        liquido = self.sal_bruto - (self.sal_bruto * Funcionario.INSS / 100)
        return liquido