from __future__ import annotations

import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_postgres import PGVector

load_dotenv()


def get_required_env(key: str) -> str:
    value = os.getenv(key)
    if not value:
        raise RuntimeError(f"Variável de ambiente {key} não encontrada.")
    return value


def get_embeddings() -> OpenAIEmbeddings:
    return OpenAIEmbeddings(model=get_required_env("OPENAI_MODEL"))


def get_vector_store() -> PGVector:
    return PGVector(
        embeddings=get_embeddings(),
        collection_name=get_required_env("PGVECTOR_COLLECTION"),
        connection=get_required_env("PGVECTOR_URL"),
        use_jsonb=True,
    )


def get_llm(model: str = "gpt-4.1-mini", temperature: float = 0) -> ChatOpenAI:
    return ChatOpenAI(model=model, temperature=temperature)