from src.evaluation.data.loader import load_results, save_results
from src.evaluation.metrics.rouge_metrics import add_rouge_l_scores
from src.evaluation.metrics.cosine_metrics import add_cosine_similarity_scores
from src.evaluation.metrics.combined_metrics import add_combined_quality_scores
from src.evaluation.metrics.llm_metrics import add_llm_scores
from src.evaluation.timing.aggregator import aggregate_metrics
from src.evaluation.timing.logger import (
    log_global_overview, log_inference_stats, log_query_string_stats,
    log_time_by_k, log_time_by_rag_technique, log_top_questions_by_time
)

INPUT_PATH = "results.json"
OUTPUT_PATH = "results_enhanced.json"

def main() -> None:
    results = load_results(INPUT_PATH)
    print(len(results))
    results = results[:5]

    add_rouge_l_scores(results)
    add_cosine_similarity_scores(results)
    add_combined_quality_scores(results, w_rouge=0.5, w_cosine=0.5)
    add_llm_scores(results)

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
