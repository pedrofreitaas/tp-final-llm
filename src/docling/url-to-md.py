import os
from docling.document_converter import DocumentConverter, HTMLFormatOption
from docling.datamodel.pipeline_options import PdfPipelineOptions, BaseOptions
from docling.datamodel.base_models import InputFormat
from urllib.parse import urlparse
from typing import Optional
import trafilatura

def save_url_as_markdown(url: str, output_path: str) -> str:
    """
    Baixa um documento via URL, converte em Markdown e salva no caminho especificado.

    Args:
        url (str): URL do documento (ex: PDF, DOCX, PPTX, HTML).
        output_path (str): Caminho completo do arquivo Markdown de saída.

    Returns:
        str: Caminho absoluto do arquivo salvo.
    """
    converter = DocumentConverter(format_options={
        InputFormat.PDF: HTMLFormatOption(),
        InputFormat.HTML: HTMLFormatOption(),
    })

    result = converter.convert(url)
    markdown = result.document.export_to_markdown()
    
    if markdown.strip() == "":
        downloaded = trafilatura.fetch_url(url)

        if downloaded:
            markdown = trafilatura.extract(downloaded, output_format="markdown", include_formatting=True)
            
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(markdown)

    return os.path.abspath(output_path)

def process_urls_from_file(txt_path: str, output_dir: str, prefix: Optional[str] = "doc") -> None:
    """
    Lê um arquivo .txt com URLs (uma por linha) e converte cada uma para Markdown.

    Args:
        txt_path (str): Caminho do arquivo .txt contendo as URLs.
        output_dir (str): Diretório onde os arquivos .md serão salvos.
        prefix (str): Prefixo usado para nomear os arquivos.
    """
    os.makedirs(output_dir, exist_ok=True)

    with open(txt_path, "r", encoding="utf-8") as file:
        for i, line in enumerate(file, start=1):
            url = line.strip()
            if not url:
                continue

            # Gera nome limpo com base na URL
            parsed = urlparse(url)
            filename = f"{prefix}_{i}.md"

            # Opcionalmente, incluir parte do domínio no nome
            if parsed.netloc:
                domain = parsed.netloc.replace(".", "_")
                filename = f"{prefix}_{domain}_{i}.md"

            output_path = os.path.join(output_dir, filename)
            print(f"🔄 Convertendo ({i}) {url} → {output_path}")

            try:
                saved = save_url_as_markdown(url, output_path)
                print(f"✅ Salvo em: {saved}\n")
            except Exception as e:
                print(f"❌ Erro ao processar {url}: {e}\n")

if __name__ == "__main__":
    import sys

    if len(sys.argv) != 4:
        print("Uso: python url-to-md.py caminho/arquivo.txt diretorio/saida prefixo")
        sys.exit(1)

    txt_file = sys.argv[1]
    output_directory = sys.argv[2]
    file_prefix = sys.argv[3]

    process_urls_from_file(txt_file, output_directory, file_prefix)
