from collections import defaultdict
from typing import List, Dict, Any

RAG_TECHNIQUES = ["default", "mmr", "max_means", "max_min"]

def aggregate_metrics(results: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Iterate over all results and compute aggregated timing metrics.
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
        q_time = float(item.get("query_string_time_secs", 0.0))
        total_query_time += q_time

        k_value = item.get("k")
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

        if k_value is not None:
            time_by_k[k_value] += record_total_time
            count_by_k[k_value] += 1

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
