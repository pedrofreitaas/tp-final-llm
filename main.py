"""main.py script"""

from src.chroma.client import collection
from src.chroma.populate import populate

if __name__ == "__main__":
    populate(documents_path="documents/pdf")
    populate(documents_path="documents/md")
    
    results = collection.query(
        query_texts=["ITIL definition by PeopleCert+"],
        n_results=2
    )

    print("Query Results:")
    print(results)
