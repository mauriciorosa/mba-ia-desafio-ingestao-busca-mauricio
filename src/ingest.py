from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

from common import get_required_env, get_vector_store

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150

# Função para obter o caminho do PDF, com validação
def get_pdf_path() -> Path:
    pdf_from_env = Path(get_required_env("PDF_PATH"))
    pdf_path = pdf_from_env
   
    if not pdf_path.exists():
        raise FileNotFoundError(
            f"Arquivo PDF não encontrado em: {pdf_path}. Defina PDF_PATH no .env ou ajuste o caminho padrão."
        )
    return pdf_path

# Função principal de ingestão do PDF
def ingest_pdf() -> int:
    for key in ["OPENAI_API_KEY", "OPENAI_MODEL", "PGVECTOR_URL", "PGVECTOR_COLLECTION"]:
        get_required_env(key)

    pdf_path = get_pdf_path()
    print(f"Carregando PDF de: {pdf_path}")

    documents = PyPDFLoader(str(pdf_path)).load()
    if not documents:
        raise RuntimeError("Nenhum conteúdo foi carregado do PDF.")

    chunks = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        add_start_index=False,
    ).split_documents(documents)

    if not chunks:
        raise RuntimeError("Erro ao criar os chunks. Verifique os parâmetros fornecidos.")

    enriched = [
        Document(
            page_content=chunk.page_content,
            metadata={k: v for k, v in chunk.metadata.items() if v not in ("", None)},
        )
        for chunk in chunks
    ]

    ids = [f"doc-{i}" for i in range(len(enriched))]
    store = get_vector_store()
    store.add_documents(enriched, ids=ids)

    print(
        f"Ingestão concluída: {len(enriched)} chunks salvos no pgVector "
        f"(chunk_size={CHUNK_SIZE}, overlap={CHUNK_OVERLAP})."
    )
    return len(enriched)


if __name__ == "__main__":
    ingest_pdf()