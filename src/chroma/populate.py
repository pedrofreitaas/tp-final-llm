"""
Populate the Chroma collection with initial documents.
"""

from pathlib import Path
from src.chroma.client import collection
from src.docling.client import doc_to_md_and_chunks
import os


def populate(documents_path: str):
    """Popula a coleção Chroma com documentos de um diretório."""
    doc_path = Path(documents_path)
    if not doc_path.exists() or not doc_path.is_dir():
        raise ValueError(
            f"O caminho fornecido não é um diretório válido: {documents_path}")

    all_chunks = []

    for pdf_file in doc_path.glob("*.pdf"):
        print(f"Processando: {pdf_file}")
        md, chunks = doc_to_md_and_chunks(str(pdf_file))
        # Atribui IDs baseados no nome do arquivo a cada chunk
        for idx, chunk in enumerate(chunks):
            chunk_id = f"{pdf_file.stem}_chunk_{idx}"
            meta = chunk.get("meta", {})
            meta["id"] = chunk_id
            meta["source"] = pdf_file.name
            chunk["meta"] = meta
        all_chunks.extend(chunks)

    for md_file in doc_path.glob("*.md"):
        print(f"Processando: {md_file}")
        md, chunks = doc_to_md_and_chunks(str(md_file))
        # Atribui IDs baseados no nome do arquivo a cada chunk
        for idx, chunk in enumerate(chunks):
            chunk_id = f"{md_file.stem}_chunk_{idx}"
            meta = chunk.get("meta", {})
            meta["id"] = chunk_id
            meta["source"] = md_file.name
            chunk["meta"] = meta
        all_chunks.extend(chunks)

    batch_size = int(os.getenv("CHROMA_BATCH_SIZE", 10))

    for i in range(0, len(all_chunks), batch_size):
        chunks = all_chunks[i:i + batch_size]
        documents = [chunk["enriched_text"] for chunk in chunks]
        ids = [chunk["meta"]["id"] for chunk in chunks]

        collection.upsert(
            documents=documents,
            ids=ids
        )

    print(f"População concluída. Total de chunks inseridos: {len(all_chunks)}")
