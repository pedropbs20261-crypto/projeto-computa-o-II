#importação das bibliotecas necessárias:
from datetime import datetime
import json
import random
from datetime import timedelta


# Caminhos locais para recuperar os dados processados

gates_arq = "dados_gates.json"
voos_arq = "dados_voos.json"

def recuperar_dados(arquivo) -> dict:
    """
      Função que tenta recuperar os dicionários salvos anteriormente e os salvar em variáveis.
      Args:
          arquivo (str): caminho do arquivo que deve ser lido.
      Returns:
          dict: É o tipo de dado que está dentro do arquivo. Como foram salvos dicts, o tipo é dict.
    """
    while True:
        try:
            with open(arquivo, "r", encoding='utf-8') as dados:
                linhas = json.load(dados)
                return linhas
        except FileNotFoundError:
            print("Arquivo não encontrado, por favor, informe outro caminho.")
            arquivo = str(input("Digite outro caminho:"))

# Abaixo, executamos a função que acabou de ser definida, e salvamos os
# dicionários em duas variáveis.

gates_dict = recuperar_dados(gates_arq)
timetable_dict = recuperar_dados(voos_arq)

# O dicionário timetable_dict possui horários de chegada e sáida para cada
# voo no formato de strings, mas eles precisam do formato datetime. Para fazer a
# conversão, foi definida a função abaixo:

def conversao(dicionario) -> dict:
    """
      Função que corrige os horários de chegada e saída de cada voo para o formato datetime no dicionário timetable_dict.
      Também corrige a string da chave tamanho.
      Args:
          dicionario (dict): dicionário em que deve ser feita a correção.
      Returns:
          dict: Novo dicionário já com correções.
    """
    for voo, info in dicionario.items():
        info["chegada"] = datetime.strptime(info["chegada"], "%H:%M")
        info["saída"] = datetime.strptime(info["saída"], "%H:%M")
        info["tamanho"] = info["tamanho"].strip()
    return dicionario

# Chamada da função acima para correção do formato dos horários:

timetable_dict = conversao(timetable_dict)

# Adaptação do código para POO:
# Definição das classes Gate, Voo e Tempo:

class Gate:
    """
      Essa classe representa os locais para onde os voos são direcionados após pousarem.

      Attributes:
          numero_gate (str): É a identificação do gate.
          tamanho (str): são os tamanhos de aeronaves compatíveis com o respectivo gate. Foi adotado o padrão de letras
              de A até E, sendo A a menor até E, que é a maior classe. Além disso, estas letras estão separadas por vírgulas.
          usado_por (NoneType or str): Informa  o número do voo que está ocupando o gate. Por padrão, ele recebe o valor None,
                indicando que o gate está vazio.
    """
    # Declaração dos atributos:
    def __init__(self, numero_gate, tamanho):
        """
            Inicializa os atributos de instância da classe gate.
            Args:
                numero_gate (str): é a string com o número/nome do gate.
                tamanho (str): é a string com os tamanhos compatíveis.
        """

        self.numero_gate = numero_gate
        self.tamanho = tamanho
        self.usado_por = None

class Voo:
    """
      Cada objeto instanciado a partir dessa classe é um voo.

      Attributes:
          numero_voo (str): É o identificador do voo, que possui formato 'FL...'.
          chegada (datetime): É o horário de pouso do voo. Usado para fazer as comparações mais abaixo no programa.
          saída (datetime): É o horário de decolagem do voo. Usado para fazer as comparações mais abaixo no programa.
          tamanho (str): É o tamanho da aeronave que está realizando o voo. Neste caso, há uma string com uma letra
              (qualquer uma entre A e E).
      """
    voo_gate = {} #Este dicionário representa o estado do aeroporto em cada instante de tempo do programa.

    # Declaração dos atributos:
    def __init__(self, numero_voo, chegada, saída, tamanho):
        """
            Declaração dos atributos de instância da classe voos.
            Args:
                numero_voo (str): identificador do voo.
                chegada (datetime): horário de chegada do voo.
                saída (datetime): horário de saída do voo.
                tamanho (str): tamanho da aeronave.
        """
        self.numero_voo = numero_voo
        self.chegada = chegada
        self.saída = saída
        self.tamanho = tamanho
        self.gate_atribuido = None

    # Declaração dos métodos:
    def atribuir(self, lista_gates):
        """
            Este método de instância filtra os gates compatíveis com a instância (voo) a partir dos critérios tamanho e disponibilidade.
            Args:
                lista_gates (list): é a lista com os gates do aeroporto. Cada item da lista é um objeto da classe Gate.
        """
        gates_disp = []
        for gate in lista_gates:
            if self.tamanho in gate.tamanho and gate.usado_por is None:
                gates_disp.append(gate)
        if gates_disp:
            gate_escolhido = random.choice(gates_disp)
            self.gate_atribuido = gate_escolhido
            gate_escolhido.usado_por = self
            Voo.voo_gate[self.numero_voo] = gate_escolhido.numero_gate

    def desatribuir(self):
        """
            Este método de instância é acionado quando está no horário de partida do voo. Ele atualiza o estado do gate para disponível,
            o do voo para nenhum e apaga o voo do dict voo_gate.
            Args:
                self
        """
        if self.gate_atribuido:
            self.gate_atribuido.usado_por = None
            self.gate_atribuido = None
            if self.numero_voo in Voo.voo_gate.keys():
                del Voo.voo_gate[self.numero_voo]

class Tempo:
    """
      Essa classe representa o tempo no programa.

      Attributes:
          tempo_atual (datetime): Representa o tempo no programa.
    """
    # Declaração dos atributos:
    def __init__(self, inicio_datetime):
        """
             Declaração dos atributos de instância da classe tempo.
             Args:
                 inicio_datetime (datetime): É o horário de início informado ao programa.
        """

        self.tempo_atual = inicio_datetime
    # Declaração dos métodos:
    def avancar_minuto(self, minutos=1):
        """
             Método que avança o tempo em um minuto.
             Args:
                 minutos (int): Indica o incremento que deve ser feito ao tempo_atual no programa.
                     Por padrão, ele é de um minuto para cada atualização.
        """
        self.tempo_atual += timedelta(minutes=minutos)

    def obter_tempo(self) -> datetime:
        """
              Método que informa qual o tempo atual para o programa. Neste caso,
              ele facilita fazer comparações de horário e é usado de forma interna pelo programa.

              Returns:
                  datetime: É o horário que está no programa no momento em que este método é acionado.
        """
        return self.tempo_atual

    def __str__(self) -> str:
        """
              Outro método que permite saber o tempo atual para o programa. Ele facilita
              acessar o horário para informar ao usuário,
              uma vez que basta fazer um print do objeto da classe Tempo.

              Returns:
                  str: retorna o horário ao usuário com o intuito de informá-lo.
        """
        return self.tempo_atual.strftime("%H:%M")

# Instanciação dos objetos das classes Gate e Voo. Eles já serão salvos em listas:

gates_list = []
for num, tam in gates_dict.items():
    gates_list.append(Gate(num, tam))

voos_list = []
for num, info in timetable_dict.items():
    voos_list.append(Voo(num, info["chegada"], info["saída"], info["tamanho"]))
