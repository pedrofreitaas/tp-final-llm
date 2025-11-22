from rouge_score import rouge_scorer
from typing import List, Dict, Any

RAG_TECHNIQUES = ["default", "mmr", "max_means", "max_min"]

def add_rouge_l_scores(result: Dict[str, Any]) -> None:
    """
    Add ROUGE-L scores to each result item.
    """
    print(f"Processing ROUGE-L scores")
    
    scorer = rouge_scorer.RougeScorer(["rougeL"], use_stemmer=True)

        
    reference = result.get("expected_answer", "") or ""

    for tech in RAG_TECHNIQUES:
        answer_key = f"{tech}_final_answer"
        rouge_key = f"{tech}_rougeL"

        candidate = result.get(answer_key)
        if not candidate:
            continue

        scores = scorer.score(reference, candidate)
        rouge_l = scores["rougeL"].fmeasure
        result[rouge_key] = rouge_l
