from langchain_core.prompts import PromptTemplate

from common import get_llm, get_vector_store


PROMPT_TEMPLATE = """
CONTEXTO:
{context}

REGRAS:
- Responda somente com base no CONTEXTO.
- Se a informação não estiver explicitamente no CONTEXTO, responda:
  "Não tenho informações necessárias para responder sua pergunta."
- Nunca invente ou use conhecimento externo.
- Nunca produza opiniões ou interpretações além do que está escrito.

EXEMPLOS DE PERGUNTAS FORA DO CONTEXTO:
Pergunta: "Qual é a capital da França?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Quantos clientes temos em 2024?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Você acha isso bom ou ruim?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

PERGUNTA DO USUÁRIO:
{question}

RESPONDA A "PERGUNTA DO USUÁRIO"
"""


def search(question: str) -> str:

    store = get_vector_store()

    results = store.similarity_search(
        question,
        k=10
    )

    context = "\n\n".join([doc.page_content for doc in results])

    prompt = PromptTemplate.from_template(PROMPT_TEMPLATE)

    final_prompt = prompt.format(
        context=context,
        question=question
    )

    llm = get_llm()

    response = llm.invoke(final_prompt)

    return response.content