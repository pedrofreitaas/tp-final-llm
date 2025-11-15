from rouge_score import rouge_scorer
from typing import List, Dict, Any

RAG_TECHNIQUES = ["default", "mmr", "max_means", "max_min"]

def add_rouge_l_scores(results: List[Dict[str, Any]]) -> None:
    """
    Add ROUGE-L scores to each result item.
    """
    scorer = rouge_scorer.RougeScorer(["rougeL"], use_stemmer=True)

    for item in results:
        reference = item.get("expected_answer", "") or ""

        for tech in RAG_TECHNIQUES:
            answer_key = f"{tech}_final_answer"
            rouge_key = f"{tech}_rougeL"

            candidate = item.get(answer_key)
            if not candidate:
                continue

            scores = scorer.score(reference, candidate)
            rouge_l = scores["rougeL"].fmeasure
            item[rouge_key] = rouge_l
