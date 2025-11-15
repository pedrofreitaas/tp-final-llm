from typing import Dict, Any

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
        count = stats["count"] or 1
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
