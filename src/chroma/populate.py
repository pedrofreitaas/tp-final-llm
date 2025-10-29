"""
Populate the Chroma collection with initial documents.
"""

from pathlib import Path
from src.chroma.client import collection
from src.docling.client import doc_to_md_and_chunks

def populate(documents_path: str):
    """Popula a coleção Chroma com documentos de um diretório."""
    doc_path = Path(documents_path)
    if not doc_path.exists() or not doc_path.is_dir():
        raise ValueError(f"O caminho fornecido não é um diretório válido: {documents_path}")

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

    # Inserir todos os chunks na coleção Chroma
    documents = [chunk["enriched_text"] for chunk in all_chunks]
    ids = [chunk["meta"]["id"] for chunk in all_chunks]

    collection.upsert(
        documents=documents,
        ids=ids
    )

    print(f"População concluída. Total de chunks inseridos: {len(all_chunks)}")
