"""
SEARCH WITH MEMORY

Este módulo é responsável por:
1. Buscar documentos relevantes no pgvector
2. Construir o contexto para a LLM
3. Manter memória da conversa
4. Retornar a resposta da LLM
"""

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

from common import get_llm, get_vector_store

# --------------------------------------------------
# PROMPT
# --------------------------------------------------
# Prompt utilizado pela LLM.
#
# Estrutura:
# - system: define regras do modelo
# - history: memória da conversa
# - human: pergunta atual do usuário
#
# O contexto recuperado do banco vetorial é injetado
# no campo {context}.

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
Responda somente usando o CONTEXTO fornecido.

Se a informação não estiver no CONTEXTO responda:
"Não tenho informações necessárias para responder sua pergunta."

Nunca invente informação.
Nunca use conhecimento externo.

CONTEXTO:
{context}
"""
    ),
    MessagesPlaceholder("history"),
    ("human", "{question}")
])

# --------------------------------------------------
# MEMORY STORE
# --------------------------------------------------
# Dicionário que guarda o histórico de cada sessão.
#
# Exemplo:
#
# {
#   "session1": [mensagens...],
#   "session2": [mensagens...]
# }

session_store: dict[str, InMemoryChatMessageHistory] = {}

def get_session_history(session_id: str) -> InMemoryChatMessageHistory:
    """
    Retorna o histórico de mensagens de uma sessão.

    Se a sessão não existir, ela é criada.
    """

    if session_id not in session_store:
        session_store[session_id] = InMemoryChatMessageHistory()

    return session_store[session_id]


# --------------------------------------------------
# RETRIEVAL FUNCTION
# --------------------------------------------------
# Responsável por buscar os documentos relevantes
# no banco vetorial.

def retrieve_context(question: str, k: int = 10) -> str:
    """
    Busca os k documentos mais relevantes no pgvector
    e concatena o conteúdo para formar o contexto.
    """

    # --------------------------------------------------
    # VECTOR STORE
    # --------------------------------------------------
    # Conecta ao banco vetorial (pgvector)
    # Esse banco contém os embeddings dos chunks do PDF
    # e permite fazer busca semântica.
    store = get_vector_store()

    results = store.similarity_search(
        question,
        k=k
    )

    context = "\n\n".join(doc.page_content for doc in results)

    # Limite simples de contexto para evitar prompts gigantes
    MAX_CONTEXT_CHARS = 6000
    context = context[:MAX_CONTEXT_CHARS]

    return context


# --------------------------------------------------
# SEARCH FUNCTION
# --------------------------------------------------
# Função principal chamada pelo chat CLI.

def search_with_memory(question: str, session_id: str = "default-session") -> str:
    """
    Executa o fluxo completo de RAG com memória.

    Passos:
    1. Recupera contexto relevante do pgvector
    2. Envia contexto + histórico + pergunta para a LLM
    3. Retorna resposta gerada
    """

    # Recupera contexto do banco vetorial
    context = retrieve_context(question)

    # --------------------------------------------------
    # LLM
    # --------------------------------------------------
    # Inicializa o modelo de linguagem.
    # A função get_llm vem do common.py.
    llm = get_llm()

    # Pipeline LangChain:
    # prompt -> LLM
    chain = prompt | llm

    # --------------------------------------------------
    # CHAIN COM MEMÓRIA
    # --------------------------------------------------
    # RunnableWithMessageHistory injeta automaticamente
    # o histórico da conversa no prompt.
    conversational_chain = RunnableWithMessageHistory(
        chain,
        get_session_history,
        input_messages_key="question",
        history_messages_key="history",
    )

    # Invoca a chain com memória
    response = conversational_chain.invoke(
        {
            "question": question,
            "context": context
        },
        config={
            "configurable": {
                "session_id": session_id
            }
        }
    )

    return response.content