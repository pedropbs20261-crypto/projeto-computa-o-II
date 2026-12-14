# importação das bibliotecas necessárias para o programa funcionar:
import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from datetime import datetime
import time
from POO import Tempo, Voo, gates_dict, gates_list, voos_list

# Configuração do ínício da página do app Streamlit com um título:
st.set_page_config(page_title="Localizador de Portão - Aeroporto", layout="centered")

st.title("✈️ Mapa de Rota do Terminal")
st.write("Acompanhe o caminho exato do Totem de informações até o seu portão de embarque.")

# Caminhos relativos locais do projeto
GATES_ARQ = "dados_gates.json"
consulta_arq = "active_query.json"
INTERVALO_SIMULACAO_SEG = 5.0

# Cores de paleta profissional (estilo Blueprint moderno)
cor_fundo = "#1a2530"
cor_paredes = "#2c3e50"
cor_interno = "#34495e"
cor_pista = "#111822"
cor_texto = "#000000"
cor_seguranca = "#e74c3c"

# Inicializa o relógio e os objetos da simulação no estado da sessão do Streamlit:
if "relogio" not in st.session_state:
    Voo.voo_gate.clear()
    for g in gates_list:
        g.usado_por = None
    for v in voos_list:
        v.gate_atribuido = None

    if voos_list:
        primeiro_horario = min(voo.chegada for voo in voos_list)
    else:
        primeiro_horario = datetime.strptime("06:00", "%H:%M")

    st.session_state.relogio = Tempo(primeiro_horario)
    st.session_state.gates_list = gates_list
    st.session_state.voos_list = voos_list
    st.session_state.ultimo_tick = time.monotonic()

relogio = st.session_state.relogio
gates_sim = st.session_state.gates_list
voos_sim = st.session_state.voos_list


def atualizar_tempo_e_voos(avancar_minutos=1) -> None:
    """
    Principal função da simulação. É responsável por avançar o tempo e simular o papel do controlador de voo,
    uma vez que atribui um gate quando o voo pousa e desatribui quando é a hora da partida.
    Args:
        avancar_minutos (int): quantidade de minutos a avançar após avaliar o instante atual.
    Returns:
        None
    """
    tempo_atual = relogio.obter_tempo()
    for voo in voos_sim:
        if voo.chegada <= tempo_atual < voo.saída:
            if not voo.gate_atribuido:
                voo.atribuir(gates_sim)
        elif tempo_atual >= voo.saída:
            voo.desatribuir()
    if avancar_minutos > 0:
        relogio.avancar_minuto(avancar_minutos)


def desenho_mapa(voo, gate):
    """
    Função responsável por desenhar o mapa 2D e todas as suas figuras. Ela também traça a rota que liga o totem até
    o gate correspondente ao voo consultado.
    Args:
        voo: é o número de voo encontrado na tabela de horários.
        gate: é o gate onde está o voo encontrado na tabela de horários.
    Rerturns:
        None
    """
    lista_nomes_gates = sorted(list(gates_dict.keys()))

    # Configuração dinâmica das posições físicas dos portões de forma organizada no mapa real
    gates_coordenadas = {}
    for i, g_nome in enumerate(lista_nomes_gates):
        if i < len(lista_nomes_gates) / 2:
            # Portões no corredor superior (Norte)
            gates_coordenadas[g_nome] = (4 + i * 2.2, 14)
        else:
            # Portões no corredor inferior (Sul)
            if (i - len(lista_nomes_gates) // 2) < 4:
                gates_coordenadas[g_nome] = (4 + (i - len(lista_nomes_gates) // 2) * 2.2, 11)
            elif (i - len(lista_nomes_gates) // 2) >= 4:
                gates_coordenadas[g_nome] = (11 + (i - len(lista_nomes_gates) // 2) * 2.2, 11)

    if voo and gate:
        st.success(f"Exibindo rota ativa para o Voo **{voo}** no **{gate}**")

        # Desenho do mapa 2D realista
        fig, ax = plt.subplots(figsize=(20, 8), dpi=100)
        ax.set_facecolor(cor_pista)
        ax.set_xlim(0, 50)
        ax.set_ylim(0, 20)

        # 1. Estrutura do Lobby de Entrada
        lobby = patches.Rectangle((8, 1), 20, 4, linewidth=2, edgecolor=cor_paredes, facecolor=cor_interno, zorder=2)
        ax.add_patch(lobby)
        ax.text(15, 2.5, "LOBBY PRINCIPAL / CHECK-IN", color=cor_texto, fontsize=9, fontweight='bold', ha='center',
                va='center', zorder=3)

        # Raio-X / Controle de Segurança
        seguranca = patches.Rectangle((11, 4.2), 8, 0.8, linewidth=1, edgecolor=cor_seguranca, facecolor="#c0392b",
                                      alpha=0.5, zorder=2)
        ax.add_patch(seguranca)
        ax.text(15, 4.6, "CONTROLE DE SEGURANÇA (RAIO-X)", color=cor_texto, fontsize=8, fontweight='bold', ha='center',
                va='center', zorder=3)

        # 2. Corredor Central (Concourse)
        corredor_central = patches.Rectangle((13, 5), 4, 6, linewidth=2, edgecolor=cor_paredes, facecolor=cor_interno,
                                             zorder=2)
        ax.add_patch(corredor_central)
        ax.text(15, 8, "DUTY FREE", color=cor_texto, fontsize=8, style='italic', ha='center', va='center', zorder=3)

        # 3. Concurso de Embarque (Lado Principal)
        concurso_norte = patches.Rectangle((3, 11), 40, 3, linewidth=2, edgecolor=cor_paredes, facecolor=cor_interno,
                                           zorder=2)
        ax.add_patch(concurso_norte)
        ax.text(15, 12.5, "CONCURSO DE EMBARQUE", color=cor_texto, fontsize=10, fontweight='bold', ha='center',
                va='center', zorder=3)

        # 4. Portões de Embarque (Físicos)
        for nome_g, pos in gates_coordenadas.items():
            direcao = 1 if pos[1] == 14 else -1
            # Corpo do portão/jetbridge
            gate_box = patches.Rectangle((pos[0] - 0.8, pos[1]), 1.6, 0.8 * direcao, color="#f39c12", alpha=0.6,
                                         zorder=3)
            ax.add_patch(gate_box)

            # Círculo indicador do portão
            circulo_cor = "#ff2222" if nome_g == gate else "#27ae60"
            ax.plot(pos[0], pos[1] + (0.8 * direcao), 'o', color=circulo_cor, markersize=8, zorder=4)
            ax.text(pos[0], pos[1] + (1.2 * direcao), nome_g, color=cor_texto, fontsize=8, fontweight='bold', ha='center',
                    va='center')

        # 5. Totem
        totem_posicao = (15, 3)
        ax.plot(totem_posicao[0], totem_posicao[1], marker='o', color='#3498db', markersize=12, markeredgecolor='white',
                markeredgewidth=2, zorder=5)
        ax.text(totem_posicao[0], totem_posicao[1] - 0.6, "VOCÊ ESTÁ AQUI", color='#3498db', fontsize=8,
                fontweight='bold', ha='center', va='top', zorder=5)

        # 6. Traçado de Rota Dinâmica
        if gate in gates_coordenadas:
            g_pos = gates_coordenadas[gate]
            # Caminho inteligente: Totem -> Segurança -> Corredor Central -> Corredor Embarque -> Portão
            caminho_x = [totem_posicao[0], 15, 15, 15, g_pos[0], g_pos[0]]
            caminho_y = [totem_posicao[1], totem_posicao[1], 4.6, 12.5, 12.5, g_pos[1]]

            ax.plot(caminho_x, caminho_y, color="#00ffcc", linestyle="-", linewidth=3, zorder=4)

            # Adiciona pequenas setas indicadoras de direção
            for i in range(len(caminho_x) - 1):
                dx = (caminho_x[i + 1] - caminho_x[i]) * 0.5
                dy = (caminho_y[i + 1] - caminho_y[i]) * 0.5
                ax.annotate("", xy=(caminho_x[i] + dx, caminho_y[i] + dy), xytext=(caminho_x[i], caminho_y[i]),
                            arrowprops=dict(arrowstyle="->", color="#00ffcc", lw=1.5), zorder=4)

        plt.axis('off')
        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)
    else:
        st.info("Digite um código de voo estacionado no momento para visualizar a rota no mapa...")


@st.fragment(run_every=5)
def paineis_simulacao_e_consulta():
    """
    Função que executa a simulação e recebe a entrada do usuário para analisá-la.
    Além disso, ela executa a função desenho_mapa(voo, gate).
    Args:
        None
    Returns:
        None
    """
    agora_real = time.monotonic()
    if agora_real - st.session_state.ultimo_tick >= INTERVALO_SIMULACAO_SEG:
        atualizar_tempo_e_voos(avancar_minutos=1)
        st.session_state.ultimo_tick = agora_real

    tempo_atual = relogio.obter_tempo()

    st.caption(f"🕒 Horário atual da simulação: **{relogio}**")

    codigo_voo_input = st.text_input(
        "Digite o código do voo para consulta:",
        placeholder="Ex.: FL001"
    ).strip().upper()

    codigo_voo = None
    gate_nome = None

    if codigo_voo_input:
        voo_encontrado = next((voo for voo in voos_sim if voo.numero_voo.strip().upper() == codigo_voo_input), None)

        if voo_encontrado:
            if tempo_atual < voo_encontrado.chegada:
                st.info(f"[{relogio}] O voo **{voo_encontrado.numero_voo}** ainda não pousou (chegada às {voo_encontrado.chegada.strftime('%H:%M')}).")
            elif tempo_atual >= voo_encontrado.saída:
                st.info(f"[{relogio}] O voo **{voo_encontrado.numero_voo}** já partiu (saída às {voo_encontrado.saída.strftime('%H:%M')}).")
            else:
                gate_nome = Voo.voo_gate.get(voo_encontrado.numero_voo)
                if gate_nome:
                    codigo_voo = voo_encontrado.numero_voo
                    st.success(f"[{relogio}] O voo **{codigo_voo}** está estacionado no gate **{gate_nome}**.")
                else:
                    st.warning(f"[{relogio}] O voo **{voo_encontrado.numero_voo}** está aguardando liberação de gate.")
        else:
            st.warning(f"[{relogio}] Voo **{codigo_voo_input}** não encontrado na lista.")

    desenho_mapa(codigo_voo, gate_nome)


paineis_simulacao_e_consulta()
