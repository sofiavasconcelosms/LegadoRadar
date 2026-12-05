
import streamlit as st

from analyzer import analyze_code
from ai_analyzer import analyze_with_ai


# ==========================================
# 1. CONFIGURAÇÃO DA PÁGINA
# ==========================================

st.set_page_config(
    page_title="LegadoRadar",
    page_icon="🔎",
    layout="wide"
)


# ==========================================
# 2. CABEÇALHO
# ==========================================

st.markdown(
    """
    <div style="display: flex; align-items: center; gap: 12px;">
        <svg width="34" height="34" viewBox="0 0 24 24"
             fill="none" stroke="#111111"
             stroke-width="2.2" stroke-linecap="round">
            <circle cx="10.8" cy="10.8" r="7.2"/>
            <line x1="16.2" y1="16.2" x2="22" y2="22"/>
        </svg>
        <h1 style="margin: 0;">LegadoRadar</h1>
    </div>
    """,
    unsafe_allow_html=True
)

st.write(
    "Ferramenta inteligente para identificação "
    "e análise de dívida técnica em sistemas legados."
)

st.divider()


# ==========================================
# 3. ENTRADA DO CÓDIGO
# ==========================================

st.subheader("Análise de código-fonte")

modo_entrada = st.radio(
    "Como deseja fornecer o código?",
    ["Enviar arquivo", "Colar código"],
    horizontal=True
)

codigo = ""
filename = ""

if modo_entrada == "Enviar arquivo":

    arquivo = st.file_uploader(
        "Selecione um arquivo Java",
        type=["java"],
        accept_multiple_files=False,
        help="Envie um arquivo com extensão .java."
    )

    if arquivo is not None:
        filename = arquivo.name

        try:
            codigo = arquivo.getvalue().decode("utf-8-sig")

        except UnicodeDecodeError:
            codigo = arquivo.getvalue().decode("latin-1")
            st.warning(
                "O arquivo não estava em UTF-8. "
                "Foi utilizada outra codificação para realizar a leitura."
            )

        st.success(f"Arquivo selecionado: {filename}")

else:

    filename = st.text_input(
        "Nome do arquivo",
        value="OrderController.java"
    )

    codigo = st.text_area(
        "Insira o código que deseja analisar:",
        height=280,
        placeholder="Cole seu código Java aqui..."
    )


st.caption(
    "O código será analisado estaticamente. "
    "Nenhum arquivo será executado."
)

st.divider()


# ==========================================
# 4. EXECUÇÃO DA ANÁLISE
# ==========================================

if st.button("Analisar código", type="primary"):

    if not codigo.strip():

        st.warning(
            "Envie um arquivo ou insira um código "
            "para realizar a análise."
        )

    elif not filename.strip():

        st.warning("Informe o nome do arquivo.")

    else:

        try:

            # Executa a análise estática
            resultados = analyze_code(codigo, filename)

            st.divider()
            st.subheader("Resultados da análise")

            # ==================================
            # 5. RESUMO DAS PRIORIDADES
            # ==================================

            total = len(resultados)

            alta = sum(
                1 for item in resultados
                if item["prioridade"] == "Alta"
            )

            media = sum(
                1 for item in resultados
                if item["prioridade"] == "Média"
            )

            baixa = sum(
                1 for item in resultados
                if item["prioridade"] == "Baixa"
            )

            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Total encontrado", total)
            col2.metric("Prioridade alta", alta)
            col3.metric("Prioridade média", media)
            col4.metric("Prioridade baixa", baixa)

            st.caption(f"Arquivo analisado: {filename}")

            st.divider()

            # ==================================
            # 6. DETALHAMENTO DOS INDICADORES
            # ==================================

            if resultados:

                st.write(
                    f"A análise identificou **{total} indicador(es)** "
                    "que merecem investigação."
                )

                st.subheader("Detalhamento dos indicadores")

                for item in resultados:

                    with st.expander(
                        f"{item['categoria']} | Linha {item['linha']}"
                    ):

                        st.markdown(
                            f"**Prioridade de investigação:** "
                            f"{item['prioridade']}"
                        )

                        st.markdown("**Evidência encontrada:**")

                        st.code(
                            item["evidencia"],
                            language="java"
                        )

                        st.caption(
                            "Justificativa: "
                            f"{item['justificativa_prioridade']}"
                        )

                st.info(
                    "A identificação de um indicador não comprova "
                    "a existência de dívida técnica. É necessário "
                    "analisar o contexto do código e seus impactos "
                    "na manutenção e evolução do sistema."
                )

                # ==================================
                # 7. ANÁLISE COM INTELIGÊNCIA ARTIFICIAL
                # ==================================

                st.divider()

                st.subheader("Análise inteligente do Gemini")

                with st.spinner(
                    "A IA está analisando os indicadores encontrados..."
                ):

                    analise_ia = analyze_with_ai(codigo, resultados)

                st.markdown(analise_ia)

            else:

                st.success(
                    "Nenhum indicador foi encontrado "
                    "no código analisado."
                )

                st.info(
                    "Isso não significa necessariamente que o código "
                    "não possua dívida técnica. A análise considera "
                    "apenas os indicadores implementados no protótipo."
                )

        except Exception as error:

            print(f"Erro durante a análise: {error}")

            st.error(
                "Não foi possível realizar a análise. "
                "Verifique o código enviado e tente novamente."
            )
