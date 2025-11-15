import json
from collections import defaultdict
from typing import List, Dict, Any
from rouge_score import rouge_scorer
import numpy as np
from src.chroma.client import ollamaEmbed

INPUT_PATH = "results.json"
OUTPUT_PATH = "results_enhanced.json"

RAG_TECHNIQUES = ["default", "mmr", "max_means", "max_min"]

def load_results(path: str) -> List[Dict[str, Any]]:
    """Load the JSON file and return the list of result items."""
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["results"]

def save_results(path: str, results: List[Dict[str, Any]]) -> None:
    """Save the enhanced results (with ROUGE-L scores) to a JSON file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"results": results}, f, ensure_ascii=False, indent=2)

def add_rouge_l_scores(results: List[Dict[str, Any]]) -> None:
    """
    Add ROUGE-L scores to each result item.

    For each item, we compare:
        expected_answer  vs  <tech>_final_answer

    and store the ROUGE-L F1 score in:
        <tech>_rougeL   (e.g. default_rougeL, mmr_rougeL, ...)
    """
    # Use an existing implementation from the rouge-score library.
    scorer = rouge_scorer.RougeScorer(["rougeL"], use_stemmer=True)

    for item in results:
        reference = item.get("expected_answer", "") or ""

        for tech in RAG_TECHNIQUES:
            answer_key = f"{tech}_final_answer"
            rouge_key = f"{tech}_rougeL"

            candidate = item.get(answer_key)
            if not candidate:
                # If there is no final answer for this technique, skip
                continue

            # Compute ROUGE-L using the library implementation
            scores = scorer.score(reference, candidate)
            rouge_l = scores["rougeL"].fmeasure  # use F1 score as the main metric

            # Attach the score to the item
            item[rouge_key] = rouge_l

def compute_text_cosine_similarity(a: str, b: str) -> float:
    """
    Compute cosine similarity between two texts using the same embedding setup
    used in the inference pipeline.

    Assumptions:
      - `ollamaEmbed` is a global OllamaEmbeddingFunction instance, already
        configured like:
            ollamaEmbed = OllamaEmbeddingFunction(
                model_name=EMBEDDING_MODEL_NAME,
                url=os.getenv("OLLAMA_HOST"),
                timeout=1000
            )
      - `ollamaEmbed([text1, text2])` returns a list of embeddings, where each
        embedding is a 1D list/array of floats.
      - `np` is available (NumPy imported as `import numpy as np`).

    Returns:
      Cosine similarity in [0.0, 1.0] (or 0.0 if something is degenerate).
    """
    # Handle empty or whitespace-only texts
    a = (a or "").strip()
    b = (b or "").strip()
    if not a or not b:
        return 0.0

    # Get embeddings from Ollama (same model as your RAG pipeline)
    embeddings = ollamaEmbed([a, b])

    # Convert to NumPy arrays for cosine computation
    v1 = np.array(embeddings[0], dtype=float)
    v2 = np.array(embeddings[1], dtype=float)

    # Compute cosine similarity: (v1 · v2) / (||v1|| * ||v2||)
    denom = float(np.linalg.norm(v1) * np.linalg.norm(v2))
    if denom == 0.0:
        return 0.0

    return float(np.dot(v1, v2) / denom)

def add_cosine_similarity_scores(results: List[Dict[str, Any]]) -> None:
    """
    Add cosine similarity scores to each result item.

    For each item, we compare:
        expected_answer  vs  <tech>_final_answer

    and store the cosine similarity in:
        <tech>_cosine   (e.g. default_cosine, mmr_cosine, ...)
    """
    for item in results:
        reference = item.get("expected_answer", "") or ""

        for tech in RAG_TECHNIQUES:
            answer_key = f"{tech}_final_answer"
            cosine_key = f"{tech}_cosine"

            candidate = item.get(answer_key)
            if not candidate:
                # If there is no final answer for this technique, skip
                continue

            sim = compute_text_cosine_similarity(reference, candidate)
            item[cosine_key] = sim

def compute_combined_score(rouge_l: float, cosine: float,
                           w_rouge: float = 0.5,
                           w_cosine: float = 0.5) -> float:
    """
    Combine ROUGE-L and cosine similarity into a single quality score.

    Both inputs are assumed to be in [0, 1].
    The higher both are, the higher the final score.

    By default this is a simple weighted average:
        score = (w_rouge * rouge_l + w_cosine * cosine) / (w_rouge + w_cosine)

    You can change w_rouge / w_cosine if you want to prioritize one metric.
    """
    # Avoid division by zero if someone passes w_rouge = w_cosine = 0
    weight_sum = w_rouge + w_cosine
    if weight_sum == 0:
        return 0.0

    rouge_l = float(rouge_l or 0.0)
    cosine = float(cosine or 0.0)

    return (w_rouge * rouge_l + w_cosine * cosine) / weight_sum

def add_combined_quality_scores(results: List[Dict[str, Any]],
                                w_rouge: float = 0.5,
                                w_cosine: float = 0.5) -> None:
    """
    For each item and each technique, read:
        <tech>_rougeL
        <tech>_cosine

    and write:
        <tech>_score

    Example:
        default_rougeL, default_cosine -> default_score
        mmr_rougeL, mmr_cosine         -> mmr_score
    """
    for item in results:
        for tech in RAG_TECHNIQUES:
            rouge_key = f"{tech}_rougeL"
            cosine_key = f"{tech}_cosine"
            score_key = f"{tech}_score"

            # If either metric is missing, treat as 0.0 by default
            rouge_l = float(item.get(rouge_key, 0.0))
            cosine = float(item.get(cosine_key, 0.0))

            score = compute_combined_score(
                rouge_l=rouge_l,
                cosine=cosine,
                w_rouge=w_rouge,
                w_cosine=w_cosine,
            )
            item[score_key] = score

def aggregate_metrics(results: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Iterate over all results and compute aggregated timing metrics.

    Returns a dictionary with:
      - global metrics (totals and averages)
      - grouped metrics by k
      - grouped metrics by RAG technique
      - per-item total times (for ranking fastest/slowest)
    """
    num_records = len(results)

    total_query_time = 0.0
    total_rag_time = 0.0
    total_inference_time = 0.0
    num_inference_calls = 0

    time_by_k = defaultdict(float)
    count_by_k = defaultdict(int)

    rag_stats = {
        tech: {"rag_time": 0.0, "inference_time": 0.0, "count": 0}
        for tech in RAG_TECHNIQUES
    }

    total_time_per_item = []

    for item in results:
        # Query time
        q_time = float(item.get("query_string_time_secs", 0.0))
        total_query_time += q_time

        k_value = item.get("k")

        # Total pipeline time for this record:
        # query + all RAG times + all inference times
        record_total_time = q_time

        for tech in RAG_TECHNIQUES:
            rag_key = f"{tech}_rag_time_secs"
            inf_key = f"{tech}_inference_time_secs"

            rag_time = float(item.get(rag_key, 0.0))
            inf_time = float(item.get(inf_key, 0.0))

            total_rag_time += rag_time
            total_inference_time += inf_time
            num_inference_calls += 1

            rag_stats[tech]["rag_time"] += rag_time
            rag_stats[tech]["inference_time"] += inf_time
            rag_stats[tech]["count"] += 1

            record_total_time += rag_time + inf_time

        # Group by k
        if k_value is not None:
            time_by_k[k_value] += record_total_time
            count_by_k[k_value] += 1

        # Store per-item total time for ranking
        question_text = item.get("question", "")
        question_preview = question_text.replace("\n", " ")
        if len(question_preview) > 100:
            question_preview = question_preview[:100] + "..."

        total_time_per_item.append(
            {
                "id": item.get("id"),
                "question_preview": question_preview,
                "total_time": record_total_time,
            }
        )

    overall_total_time = total_query_time + total_rag_time + total_inference_time

    avg_time_per_record = overall_total_time / num_records if num_records else 0.0
    avg_inference_per_call = (
        total_inference_time / num_inference_calls if num_inference_calls else 0.0
    )
    avg_inference_per_record = (
        total_inference_time / num_records if num_records else 0.0
    )
    avg_query_time_per_record = (
        total_query_time / num_records if num_records else 0.0
    )

    return {
        "num_records": num_records,
        "num_inference_calls": num_inference_calls,
        "total_query_time": total_query_time,
        "total_rag_time": total_rag_time,
        "total_inference_time": total_inference_time,
        "overall_total_time": overall_total_time,
        "avg_time_per_record": avg_time_per_record,
        "avg_inference_per_call": avg_inference_per_call,
        "avg_inference_per_record": avg_inference_per_record,
        "avg_query_time_per_record": avg_query_time_per_record,
        "time_by_k": time_by_k,
        "count_by_k": count_by_k,
        "rag_stats": rag_stats,
        "total_time_per_item": total_time_per_item,
    }

def log_global_overview(metrics: Dict[str, Any]) -> None:
    """Print overall counts and total pipeline time."""
    print("============ GLOBAL OVERVIEW ============")
    print(f"Number of records: {metrics['num_records']}")
    print(f"Number of inference calls (records x techniques): {metrics['num_inference_calls']}")
    print()

    print("=== Total pipeline time (query + all RAG + all inference) ===")
    print(f"Total time: {metrics['overall_total_time']:.3f} s")
    print(f"Average total time per record: {metrics['avg_time_per_record']:.3f} s")
    print()

def log_query_string_stats(metrics: Dict[str, Any]) -> None:
    """Print total and average time spent generating query strings."""
    print("=== Query string generation time ===")
    print(f"Total query string time: {metrics['total_query_time']:.3f} s")
    print(
        f"Average query string time per record: "
        f"{metrics['avg_query_time_per_record']:.3f} s"
    )
    print()

def log_inference_stats(metrics: Dict[str, Any]) -> None:
    """Print total and average inference time."""
    print("=== Inference time (global) ===")
    print(f"Total inference time (all techniques): {metrics['total_inference_time']:.3f} s")
    print(f"Average inference time per call: {metrics['avg_inference_per_call']:.3f} s")
    print(
        "Average inference time per record (sum of all techniques): "
        f"{metrics['avg_inference_per_record']:.3f} s"
    )
    print()

def log_time_by_k(metrics: Dict[str, Any]) -> None:
    """Print total and average pipeline time grouped by k."""
    time_by_k = metrics["time_by_k"]
    count_by_k = metrics["count_by_k"]

    print("=== Time by k (total pipeline time per k) ===")
    for k in sorted(time_by_k.keys()):
        total_k = time_by_k[k]
        count_k = count_by_k[k]
        avg_k = total_k / count_k if count_k else 0.0
        print(
            f"k = {k}: "
            f"total = {total_k:.3f} s, "
            f"average per record = {avg_k:.3f} s "
            f"(records = {count_k})"
        )
    print()

def log_time_by_rag_technique(metrics: Dict[str, Any]) -> None:
    """Print total and average time per RAG technique."""
    rag_stats = metrics["rag_stats"]

    print("=== Time by RAG technique ===")
    for tech, stats in rag_stats.items():
        count = stats["count"] or 1  # avoid division by zero
        total_rag_t = stats["rag_time"]
        total_inf_t = stats["inference_time"]
        total_pipeline_t = total_rag_t + total_inf_t

        avg_rag_t = total_rag_t / count
        avg_inf_t = total_inf_t / count
        avg_pipeline_t = total_pipeline_t / count

        print(f"Technique: {tech}")
        print(f"  RAG time      -> total = {total_rag_t:.3f} s, avg per record = {avg_rag_t:.3f} s")
        print(f"  Inference time-> total = {total_inf_t:.3f} s, avg per record = {avg_inf_t:.3f} s")
        print(f"  Pipeline total-> total = {total_pipeline_t:.3f} s, avg per record = {avg_pipeline_t:.3f} s")
        print()

def log_top_questions_by_time(metrics: Dict[str, Any], top_n: int = 10) -> None:
    """
    Print the top N fastest and slowest questions based on total pipeline time.
    """
    items = metrics["total_time_per_item"]
    items_sorted = sorted(items, key=lambda x: x["total_time"])

    fastest = items_sorted[:top_n]
    slowest = list(reversed(items_sorted[-top_n:]))

    print("============ TOP FASTEST QUESTIONS ============")
    for idx, item in enumerate(fastest, start=1):
        print(f"{idx}. id = {item['id']}, total_time = {item['total_time']:.3f} s")
        print(f"   question: {item['question_preview']}")
    print()

    print("============ TOP SLOWEST QUESTIONS ============")
    for idx, item in enumerate(slowest, start=1):
        print(f"{idx}. id = {item['id']}, total_time = {item['total_time']:.3f} s")
        print(f"   question: {item['question_preview']}")
    print()

def main() -> None:
    results = load_results(INPUT_PATH)

    add_rouge_l_scores(results)

    add_cosine_similarity_scores(results)

    add_combined_quality_scores(results, w_rouge=0.5, w_cosine=0.5)

    save_results(OUTPUT_PATH, results)

    metrics = aggregate_metrics(results)

    log_global_overview(metrics)
    log_inference_stats(metrics)
    log_query_string_stats(metrics)
    log_time_by_k(metrics)
    log_time_by_rag_technique(metrics)
    log_top_questions_by_time(metrics, top_n=10)

if __name__ == "__main__":
    main()
