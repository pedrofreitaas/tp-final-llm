from src.chroma.client import collection

def extract_doc_name(id: str) -> str:
    return id.split("_chunk_")[0]

def query(query_string: str, max_results: int):
    return collection.query(
        query_texts=[query_string],
        n_results=max_results
    )

def mmr():
    """performs max marginal relevance search"""
    pass

def max_min_scores():
    """performs max min scores search"""
    pass

def max_means(query_string: str, max_results: int):
    """performs max means scores search"""
    pass

if __name__ == "__main__":
    sample_query = "What is the capital of France?"
    results = query(sample_query, max_results=10)
    print("Query Results:", results)