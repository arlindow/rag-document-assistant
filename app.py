
import logging

import streamlit as st

from config import MODELS
from rag_engine import index_pdf, ask_question, list_indexed_documents

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


# Configuração da página
st.set_page_config(
    page_title="RAG Document Assistant",
    page_icon="📚",
    layout="wide",
)

st.title("📚 RAG Document Assistant")

st.write(
    "Converse com documentos PDF utilizando "
    "Inteligência Artificial."
)


# 1. Seleção do provedor
with st.sidebar:
    st.header("⚙️ Configurações")

    provider = st.selectbox(
        "Selecione o provedor de IA:",
        options=list(MODELS.keys()),
        index=1,
    )

    st.info(
        f"Modelo selecionado: "
        f"{MODELS[provider]['chat']}"
    )

    st.caption(
        "Cada provedor utiliza sua própria "
        "coleção vetorial."
    )


# 2. Inicialização do histórico
if "messages_by_provider" not in st.session_state:
    st.session_state.messages_by_provider = {
        "OpenAI": [],
        "Gemini": [],
    }

messages = st.session_state.messages_by_provider[provider]


# 3. Upload dos documentos
with st.sidebar:
    st.divider()
    st.header("📂 Documentos")

    uploaded_files = st.file_uploader(
        "Selecione arquivos PDF",
        type=["pdf"],
        accept_multiple_files=True,
    )

    if st.button("Processar documentos"):
        if not uploaded_files:
            st.warning("Selecione pelo menos um PDF.")

        else:
            for uploaded_file in uploaded_files:
                progress_bar = st.progress(
                    0.0,
                    text=f"Iniciando processamento de {uploaded_file.name}...",
                )

                def update_progress(done, total_chunks, file_name=uploaded_file.name):
                    ratio = min(1.0, done / max(1, total_chunks))
                    progress_bar.progress(
                        ratio,
                        text=(
                            f"{file_name}: {done}/{total_chunks} "
                            "fragmentos indexados..."
                        ),
                    )

                try:
                    with st.spinner(
                        f"Processando {uploaded_file.name}..."
                    ):
                        total = index_pdf(
                            uploaded_file,
                            provider,
                            progress_callback=update_progress,
                        )

                    progress_bar.empty()

                    if total == 0:
                        st.info(
                            f"{uploaded_file.name} "
                            "já foi indexado."
                        )
                    else:
                        st.success(
                            f"{uploaded_file.name}: "
                            f"{total} fragmentos indexados."
                        )

                except ValueError as error:
                    progress_bar.empty()
                    logger.warning(
                        "Validação falhou ao processar %s: %s",
                        uploaded_file.name,
                        error,
                    )
                    st.warning(
                        f"Não foi possível processar "
                        f"{uploaded_file.name}: {error}"
                    )

                except Exception:
                    progress_bar.empty()
                    logger.exception(
                        "Erro inesperado ao processar o documento %s",
                        uploaded_file.name,
                    )
                    st.error(
                        f"Ocorreu um erro interno ao processar "
                        f"{uploaded_file.name}. Consulte os logs da aplicação."
                    )

    st.divider()
    st.subheader("📚 Base de conhecimento")

    indexed_docs = []
    docs_load_error = False
    try:
        indexed_docs = list_indexed_documents(provider)
    except Exception:
        docs_load_error = True
        logger.exception(
            "Erro ao listar documentos indexados (provedor=%s)",
            provider,
        )
        st.error(
            "Não foi possível carregar a lista de documentos indexados. "
            "Consulte os logs da aplicação."
        )

    if not docs_load_error:
        if indexed_docs:
            st.caption(
                f"{len(indexed_docs)} documento(s) indexado(s) "
                f"em {provider}:"
            )
            for doc in indexed_docs:
                st.markdown(
                    f"- 📄 **{doc['arquivo']}**  \n"
                    f"  _{doc['paginas']} pág. · "
                    f"{doc['fragmentos']} fragmentos_"
                )
        else:
            st.info(
                f"Nenhum documento indexado para {provider} ainda."
            )

    st.divider()

    if st.button("Limpar conversa"):
        st.session_state.messages_by_provider[provider] = []
        st.rerun()


# 4. Resumo da base de conhecimento ativa na área principal
if not docs_load_error:
    if indexed_docs:
        with st.expander(
            f"📚 Base de conhecimento ativa ({provider}): "
            f"{len(indexed_docs)} documento(s)",
            expanded=False,
        ):
            for doc in indexed_docs:
                st.markdown(
                    f"- 📄 **{doc['arquivo']}** — "
                    f"{doc['paginas']} página(s) · "
                    f"{doc['fragmentos']} fragmentos indexados"
                )
    else:
        st.info(
            f"Nenhum documento na base de {provider}. "
            "Envie e processe um ou mais PDFs na barra lateral para começar."
        )


# 5. Exibir histórico
for message in messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("sources"):
            with st.expander("Fontes consultadas"):
                for source in message["sources"]:
                    st.markdown(
                        f"**{source['arquivo']} — "
                        f"Página {source['pagina']}**"
                    )
                    st.write(source["trecho"])


# 5. Campo de perguntas
question = st.chat_input(
    "Faça uma pergunta sobre seus documentos..."
)

if question:
    messages.append({
        "role": "user",
        "content": question,
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Consultando documentos..."):
                answer, sources = ask_question(
                    question,
                    provider,
                )

            st.markdown(answer)

            if sources:
                with st.expander("Fontes consultadas"):
                    for source in sources:
                        st.markdown(
                            f"**{source['arquivo']} — "
                            f"Página {source['pagina']}**"
                        )
                        st.write(source["trecho"])

        except ValueError as error:
            logger.warning(
                "Validação falhou ao responder pergunta (provedor=%s): %s",
                provider,
                error,
            )
            answer = f"Não foi possível processar a solicitação: {error}"
            sources = []
            st.warning(answer)

        except Exception:
            logger.exception(
                "Erro inesperado ao gerar resposta (provedor=%s)",
                provider,
            )
            answer = (
                "Não foi possível gerar a resposta no momento devido a um "
                "erro interno. Tente novamente ou consulte os logs da aplicação."
            )
            sources = []
            st.error(answer)

    messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources,
    })
