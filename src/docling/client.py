"""
Simple docling client script to convert a PDF to Markdown and chunk it.
"""

import sys
from pathlib import Path
from docling.document_converter import DocumentConverter
from docling.chunking import HybridChunker

def doc_to_md_and_chunks(doc_path: str):
    """Converte um documento em Markdown e o divide em pedaços (chunks) enriquecidos."""
    converter = DocumentConverter()
    dl_doc = converter.convert(source=doc_path).document

    full_markdown = dl_doc.export_to_markdown()

    chunker = HybridChunker(
        max_chunk_size=512 
    )
    chunks = []
    for chunk in chunker.chunk(dl_doc=dl_doc):
        enriched = chunker.contextualize(chunk)
        chunks.append({
            "text": chunk.text,           # texto “cru” do pedaço
            "enriched_text": enriched,    # texto enriquecido (recomendado p/ embedding)
            "meta": {
                "page_no": getattr(chunk, "page_no", None),
                "id": getattr(chunk, "uid", None),
            },
        })

    return full_markdown, chunks

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python script.py caminho/arquivo.pdf")
        sys.exit(1)

    pdf = Path(sys.argv[1])
    if not pdf.exists():
        print(f"Arquivo não encontrado: {pdf}")
        sys.exit(1)

    md, chunks = pdf_to_md_and_chunks(str(pdf))

    # Exibe um resumo rápido
    print("\n=== DOCUMENTO EM MARKDOWN (primeiros 500 chars) ===")
    print(md[:500] + ("…" if len(md) > 500 else ""))

    print(f"\n=== {len(chunks)} CHUNKS (mostrando 3) ===")
    for i, c in enumerate(chunks[:3]):
        print(f"\n--- Chunk #{i} ---")
        print(c["enriched_text"][:500] + ("…" if len(c["enriched_text"]) > 500 else ""))
