from typing import List, Dict, Any

RAG_TECHNIQUES = ["default", "mmr", "max_means", "max_min"]

def compute_combined_score(rouge_l: float, cosine: float,
                           w_rouge: float = 0.5,
                           w_cosine: float = 0.5) -> float:
    """
    Combine ROUGE-L and cosine similarity into a single quality score.
    """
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
    For each item and each technique, combine rougeL and cosine into a single score.
    """
    for item in results:
        for tech in RAG_TECHNIQUES:
            rouge_key = f"{tech}_rougeL"
            cosine_key = f"{tech}_cosine"
            score_key = f"{tech}_score"

            rouge_l = float(item.get(rouge_key, 0.0))
            cosine = float(item.get(cosine_key, 0.0))

            score = compute_combined_score(
                rouge_l=rouge_l,
                cosine=cosine,
                w_rouge=w_rouge,
                w_cosine=w_cosine,
            )
            item[score_key] = score
