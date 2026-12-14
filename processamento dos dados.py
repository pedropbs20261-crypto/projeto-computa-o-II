# importação de bibliotecas importantes para o programa funcionar:

from pprint import pprint
import json
import random
from datetime import datetime, timedelta
import time
import threading
import os

caminho = ""

# Função que executa a extração dos dados com bloco with e permite
# guardá-los em uma variável. Caso o usuário passe o caminho incorreto, ela
# pede um novo arquivo.

def le_linhas(caminho) -> list:
    """
    Função que tenta ler o conteúdo do arquivo informado. Caso não seja encontrado,
    a função informa isso ao usuário e pede uma nova entrada.

    Args:
      caminho (str): informa onde está o arquivo.
    Returns:
      list: conteúdo do arquivo. Cada elemento da lista é uma linha em formato de string.
    """
    while True:
        try:
            with open(caminho, 'r', encoding='utf-8') as dados:
                linhas = dados.readlines()
                return linhas
        except FileNotFoundError:
            print("Arquivo não encontrado, favor informar outro caminho.")
            caminho = str(input("Digite o caminho do arquivo local: "))

# Com a extração das linhas feita pela função acima, é feito o
# processamento das linhas e formação de strings na função abaixo.

def processa_linhas(linhas) -> tuple[str, str]:
    """
    Função que recebe as linhas e as transforma em duas strings separadas.

    Args:
        linhas (list): informa qual lista deve ser processada.
    Returns:
        tuple: Uma tupla contendo duas strings:
            - mapeamento_gates (str): String com a estrutura de definição dos gates.
            - flights_raw (str): String com os dados brutos dos voos.
    """
    gates = []
    voos = []
    item = 0
    while item < len(linhas):
        if linhas[item].startswith('"""'):
            gates = linhas[0:item]
        if linhas[item].startswith("flights_raw"):
            voos = linhas[item:-1]
            break
        item += 1
    mapeamento_gates = ""
    flights_raw = ""
    for gate in gates:
        mapeamento_gates += gate
    mapeamento_gates += '"""'
    for voo in voos:
        flights_raw += voo
    flights_raw += '"""'
    return mapeamento_gates, flights_raw

# As duas funções a seguir farão o tratamento de cada uma das strings criadas
# acima, e cada uma retornará um dicionário. A função tratamento_gates
# tratará a string mapeamento_gates, enquanto a tratamento_voos, a flights_raw.

def tratamento_gates(dado_bruto) -> dict:
    """
        Função que trata os dados dos gates e transforma-os em um dicionário estruturado.

        Args:
            dado_bruto (str): É a string com as informações dos gates.
        Returns:
            dict: É o dicionário com cada gate. Cada item é um par, no qual o número do gate é a chave
                  e a string de tamanhos compatíveis é o valor.
    """
    gates = []
    tamanhos = []
    separacao1 = dado_bruto.split("\n")[1:-1]
    separacao2 = []
    for par in separacao1:
        separacao2.append(par.split(":"))
    for lista in separacao2:
        gates.append(lista[0])
        tamanhos.append(lista[1].lstrip())
    dicionario_gates = {}
    i = 0
    while i < len(gates):
        dicionario_gates[gates[i]] = tamanhos[i]
        i += 1
    return dicionario_gates

def tratamento_voos(timetable) -> dict:
    """
       Função que trata os dados da tabela de horários e os transforma em um dicionário estruturado.
       Args:
           timetable (str): É a string com as informações dos voos.
       Returns:
           dict: É o dicionário com cada voo. Cada item é um par, no qual o número do voo é a chave
                 e o valor é um dicionário aninhado. Neste dicionário, há as chaves 'chegada', 'saída' e 'tamanho' com seus
                 respectivos valores.
    """
    separacao_voos = timetable.split("\n")[1:-1]
    dados_estruturados = {}
    for voo in separacao_voos:
        n_voo = voo.split(":", 1)[0]
        i_voo = voo.split(":", 1)[1]
        info_voos = {}
        info_voos["chegada"] = i_voo.split(",")[0].strip()
        info_voos["saída"] = i_voo.split(",")[1]
        info_voos["tamanho"] = i_voo.split(",")[2]
        dados_estruturados[n_voo] = info_voos
    return dados_estruturados

# Caminhos locais para salvar os dados processados

gates_arq = "dados_gates.json"
voos_arq = "dados_voos.json"

# Salvamento dos dados processados em dois arquivos separados localmente:

def salva_arquivo(gates, tabela, local1, local2) -> None:
    """
      Função que salva os dicionários com os dados em arquivos de texto separados.
      Args:
          gates (dict): É o dicionário de gates que será salvo em local1.
          tabela (dict): É o dicionário de voos que será salvo em local2.
          local1 (str): Caminho em que o arquivo deve ser salvo.
          local2 (str): Idem.
    """
    with open(local1, "w", encoding='utf-8') as arquivo:
        json.dump(gates, arquivo, ensure_ascii=False, indent=4)
        print(f"Arquivo salvo com sucesso em {local1}.")
    with open(local2, "w", encoding='utf-8') as arquivo:
        json.dump(tabela, arquivo, ensure_ascii=False, indent=4)
        print(f"Arquivo salvo com sucesso em {local2}.")

# Execução do processamento como um todo:

def processa_dados() -> None:
    """
        Esta função executa as funções definidas acima, e organiza todo o funcionamento da parte de processamento dos dados.
    """
    linhas = le_linhas(caminho)
    mapeamento_gates, flights_raw = processa_linhas(linhas)
    gates = tratamento_gates(mapeamento_gates)
    tabela = tratamento_voos(flights_raw)
    salva_arquivo(gates, tabela, gates_arq, voos_arq)
    print(f"O processamento dos dados foi concluído. Verifique os arquivos salvos em {gates_arq, voos_arq}")

# Por fim, a função que acabou de ser definida é chamada, e o processamento
# dos dados e o salvamento deles em dois arquivos localmente são executados.
if __name__ == "__main__":
    processa_dados()

