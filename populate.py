"""main.py script"""

from src.chroma.populate import populate

if __name__ == "__main__":
    populate(documents_path="documents/pdf")
    populate(documents_path="documents/md")
