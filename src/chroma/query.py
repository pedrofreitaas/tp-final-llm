from src.chroma.client import collection
import numpy as np

def extract_doc_name(id: str) -> str:
    return id.split("_chunk_")[0]

def query(query_string: str, max_results: int):
    """
    Wrapper around collection.query.
    """

    return collection.query(
        query_texts=[query_string],
        n_results=max_results,
        include=["embeddings", "metadatas", "documents", "distances"],
    )

def _cosine_similarity_matrix(vectors: np.ndarray) -> np.ndarray:
    """
    Compute cosine similarity matrix between all rows in `vectors`.
    vectors: shape (n, d)
    return: shape (n, n)
    """
    if vectors.size == 0:
        return np.zeros((0, 0))

    norms = np.linalg.norm(vectors, axis=1, keepdims=True)
    norms[norms == 0] = 1e-10  # avoid division by zero
    normalized = vectors / norms
    return normalized @ normalized.T

def mmr(
    query_string: str,
    max_results: int,
    lambda_mult: float = 0.5,
    k: int = 5,
):
    """
    Performs Max Marginal Relevance (MMR) search on top of the Chroma collection,
    using the existing `query` wrapper.

    Args:
        query_string: natural language query.
        max_results: number of candidates to retrieve from Chroma before reranking.
        lambda_mult: trade-off between relevance and diversity.
                     1.0 = only relevance; 0.0 = only diversity.
        k: how many documents to return after MMR. If None, equals max_results.

    Returns:
        A dict similar to Chroma's collection.query output, but re-ranked.
        Structure:
        {
          "ids": [[...]],
          "documents": [[...]],
          "metadatas": [[...]],
          "embeddings": [[...]],
          "distances": [[...]],
        }
    """
    if k is None:
        k = max_results

    results = query(
        query_string=query_string,
        max_results=max_results
    )

    # Chroma returns lists per query → index [0]
    doc_embeddings = np.array(results["embeddings"][0])
    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    ids = results["ids"][0]
    distances = np.array(results["distances"][0])

    n = len(doc_embeddings)
    
    # nothing to rerank, just return original results
    if n == 0:
        return results

    # Convert distances to similarities (assuming cosine distance)
    #    cosine distance = 1 - cosine_similarity
    query_sim = 1.0 - distances  # higher = more relevant

    # Doc-doc cosine similarity for diversity term
    sim_docs = _cosine_similarity_matrix(doc_embeddings)

    selected_idxs: list[int] = []
    remaining_idxs = list(range(n))

    for _ in range(min(k, n)):
        best_idx = None
        best_score = None

        for i in remaining_idxs:
            if not selected_idxs:
                diversity = 0.0
            else:
                # max similarity to already selected docs (penalty)
                diversity = sim_docs[i, selected_idxs].max()

            score = lambda_mult * query_sim[i] - (1.0 - lambda_mult) * diversity

            if (best_score is None) or (score > best_score):
                best_score = score
                best_idx = i

        selected_idxs.append(best_idx)
        remaining_idxs.remove(best_idx)

    # build a Chroma-like response dict, but re-ranked
    reranked_ids = [ids[i] for i in selected_idxs]
    reranked_docs = [documents[i] for i in selected_idxs]

    return {
        "ids": [reranked_ids],
        "documents": [reranked_docs]
    }

def max_min(
    query_string: str,
    max_results: int,
    k: int = 5
):
    """
    Performs “max-min” chunk scoring: 
    - Run a query to get top candidate chunks (with distances or similarities).
    - Each chunk has a score (e.g. similarity = 1-distance).
    - Group chunks by original document (using extract_doc_name on ids).
    - For each document, compute its score = min(chunk_scores_for_that_document).
    - Return top k documents based on that score (higher is better).
    
    Returns a dict similar to collection.query [: ids, documents, metadatas …] 
    but at document-level (not chunk-level) with each document’s best worst-chunk score.
    """
    if k is None:
        k = max_results

    # get chunk-level results including distances, embeddings, ids, documents, metadatas
    results = query(
        query_string=query_string,
        max_results=max_results
    )

    ids = results["ids"][0]
    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = np.array(results["distances"][0])

    # compute chunk similarity from distance (assuming cosine distance)
    chunk_sims = 1.0 - distances

    # group chunks by original document name
    doc_groups: dict[str, list[int]] = {}
    for idx, cid in enumerate(ids):
        doc_name = extract_doc_name(cid)
        doc_groups.setdefault(doc_name, []).append(idx)

    # compute each document’s score = min of its chunk_sims
    doc_scores: list[tuple[str, float, list[int]]] = []
    for doc_name, idx_list in doc_groups.items():
        min_score = float(np.min(chunk_sims[idx_list]))
        doc_scores.append((doc_name, min_score, idx_list))

    # sort docs by score descending (higher worst-chunk is better)
    doc_scores.sort(key=lambda x: x[1], reverse=True)

    # pick top k documents
    selected = doc_scores[:k]

    # build response with the best chunk for each doc as representative
    reranked_ids = []
    reranked_documents = []
    reranked_metadatas = []
    reranked_distances = []

    for doc_name, score, idx_list in selected:
        # choose the chunk with highest similarity among the document’s chunks
        best_idx = idx_list[np.argmax(chunk_sims[idx_list])]
        reranked_ids.append(ids[best_idx])
        reranked_documents.append(documents[best_idx])
        reranked_metadatas.append(metadatas[best_idx])
        reranked_distances.append(distances[best_idx].item())

    return {
        "ids": [reranked_ids],
        "documents": [reranked_documents]
    }

def max_means(
    query_string: str,
    max_results: int,
    k: int = 5
):
    """
    Performs “max-means” chunk scoring:
    - Run a query to get top candidate chunks (with distances).
    - Each chunk has a score (similarity = 1-distance).
    - Group chunks by original document (using extract_doc_name on ids).
    - For each document, compute its score = mean(chunk_scores_for_that_document).
    - Return top k documents based on that mean score (higher is better).
    
    Returns a dict similar to collection.query output, but at document-level.
    """
    if k is None:
        k = max_results

    # get chunk-level results including distances, ids, documents, metadatas
    results = query(
        query_string=query_string,
        max_results=max_results,
    )

    ids = results["ids"][0]
    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = np.array(results["distances"][0])

    # chunk similarity from distance
    chunk_sims = 1.0 - distances

    # group chunks by original document name
    doc_groups: dict[str, list[int]] = {}
    for idx, cid in enumerate(ids):
        doc_name = extract_doc_name(cid)
        doc_groups.setdefault(doc_name, []).append(idx)

    # compute each document’s score = mean of its chunk_sims
    doc_scores: list[tuple[str, float, list[int]]] = []
    for doc_name, idx_list in doc_groups.items():
        mean_score = float(np.mean(chunk_sims[idx_list]))
        doc_scores.append((doc_name, mean_score, idx_list))

    # sort docs by mean score descending
    doc_scores.sort(key=lambda x: x[1], reverse=True)

    # pick top k documents
    selected = doc_scores[:k]

    # build response with the best chunk for each doc as representative
    reranked_ids = []
    reranked_documents = []
    reranked_metadatas = []
    reranked_distances = []

    for doc_name, score, idx_list in selected:
        # choose the chunk with highest similarity in that document
        best_idx = idx_list[np.argmax(chunk_sims[idx_list])]
        reranked_ids.append(ids[best_idx])
        reranked_documents.append(documents[best_idx])
        reranked_metadatas.append(metadatas[best_idx])
        reranked_distances.append(distances[best_idx].item())

    return {
        "ids": [reranked_ids],
        "documents": [reranked_documents],
    }

if __name__ == "__main__":
    sample_query = "What is the capital of France?"

    results = query(sample_query, max_results=50)
    print("Plain Query Results:", results)

    mmr_results = mmr(sample_query, max_results=50, lambda_mult=0.5, k=5)
    print("MMR Results:", mmr_results)

    max_min_results = max_min(sample_query, max_results=50, k=5)
    print("Max Min Results:", max_min_results)
    
    max_means_results = max_means(sample_query, max_results=50, k=5)
    print("Max Means Results:", max_means_results)
