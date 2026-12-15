# ✈️ Simulação de Voos, Consulta de Portão e Mapa do Terminal

Aplicação interativa em **Streamlit** para simular a operação de voos e portões (*gates*) de embarque em um aeroporto, consultar o status de um voo em tempo real na interface e visualizar a rota 2D do totem de informações até o portão designado.

O projeto separa o **tratamento de dados brutos**, a **modelagem orientada a objetos (POO)** e a **simulação/visualização no Streamlit**, evitando consultas pelo terminal durante a execução do aplicativo.

---

## 📁 Estrutura do Projeto

* **Script de processamento de dados** (ex.: `processamento dos dados.py`): lê o arquivo de entrada bruto, separa e trata as informações de *gates* e horários de voos e gera `dados_gates.json` e `dados_voos.json`.
* **Módulo de POO** (ex.: `POO.py`): carrega `dados_gates.json` e `dados_voos.json`, converte os horários para `datetime` e define as classes `Gate`, `Voo` e `Tempo` (além das listas de objetos instanciados).
* **Aplicativo Streamlit** (ex.: `app.py`): executa a simulação automática do tempo, permite consultar o número do voo diretamente na tela e desenha o mapa 2D com a rota do totem até o *gate*.
* **`dados_gates.json` e `dados_voos.json`**: arquivos JSON estruturados usados pela simulação.
* **`requirements.txt`**: lista de bibliotecas Python necessárias (`streamlit` e `matplotlib`).

---

## 🛠️ Pré-requisitos

* **Python 3.10+** instalado na máquina.
* Dependências listadas no `requirements.txt`:
  ```text
  streamlit
  matplotlib
