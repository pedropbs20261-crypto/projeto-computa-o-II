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
  ```

---

## 🚀 Como Rodar Localmente

### 1. Clonar o repositório e acessar a pasta
```bash
git clone https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git
cd SEU_REPOSITORIO
```

### 2. Criar e ativar um ambiente virtual (recomendado)
* **Windows (PowerShell):**
  ```powershell
  python -m venv .venv
  .venv\Scripts\Activate.ps1
  ```
* **Linux / macOS:**
  ```bash
  python -m venv .venv
  source .venv/bin/activate
  ```

### 3. Instalar as dependências
```bash
pip install -r requirements.txt
```

### 4. Preparar os dados (`dados_gates.json` e `dados_voos.json`)
* Se `dados_gates.json` e `dados_voos.json` já estiverem na pasta do projeto, você pode avançar para o próximo passo.
* Caso precise gerar ou atualizar os arquivos JSON a partir dos dados brutos, execute o script de processamento de dados antes de abrir o app (e informe o caminho do arquivo bruto quando solicitado):
  ```bash
  python "processamento dos dados.py"
  ```

### 5. Executar o aplicativo Streamlit
Com os arquivos JSON prontos na pasta do projeto, inicie o Streamlit apontando para o arquivo principal do app (ex.: `app.py`):
```bash
streamlit run app.py
```
O navegador abrirá automaticamente no endereço local exibido no terminal (geralmente `http://localhost:8501`).

---

## 🧭 Como Usar o Aplicativo

1. **Acompanhe o relógio da simulação:** o horário simulado avança automaticamente (em passos de 1 minuto a cada intervalo configurado).
2. **Consulte um voo:** digite o código do voo no campo de consulta (ex.: `FL001`) e pressione `Enter`.
3. **Veja o status e a rota:**
   * Se o voo ainda não chegou ou já partiu, o app informa o status e o horário correspondente.
   * Se o voo estiver no horário de operação mas sem *gate* livre no momento, o app avisa que aguarda liberação de *gate*.
   * Se o voo estiver estacionado em um *gate*, o app exibe o *gate* atribuído, destaca o portão no mapa 2D e traça a rota a partir do totem (**"VOCÊ ESTÁ AQUI"**).