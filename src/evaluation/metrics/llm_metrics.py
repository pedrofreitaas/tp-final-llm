import json
from typing import List, Dict, Any, Tuple
from ollama import Client
import os

RAG_TECHNIQUES = ["default", "mmr", "max_means", "max_min"]

llamaClient = Client(host=os.getenv("OLLAMA_HOST"))
mock = False

def inference(system: str, user: str) -> str:
    if mock:
        return '{"score": 100, "is_better_than_expected": false}'
    
    response = llamaClient.chat(
        model="qwen2.5:7b",
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    )

    return response["message"]["content"]

def llm_evaluation_prompt(question: str, expected_answer: str, candidate_answer: str) -> str:
    return f"""
<|im_start|>system
Your job is to compare a CANDIDATE ANSWER against an EXPECTED ANSWER for a given QUESTION
and output a strict JSON evaluation. Follow the instructions carefully and never include
explanations or extra text in your reply.
<|im_end|>
<|im_start|>user
Task:
- Consider the QUESTION, the EXPECTED ANSWER, and the CANDIDATE ANSWER together.
- First, check whether the CANDIDATE ANSWER actually addresses the QUESTION correctly.
- Then, compare the CANDIDATE ANSWER to the EXPECTED ANSWER.
- Judge how close the candidate is in terms of correctness, coverage of key points, and clarity.
- You may consider the candidate "better than expected" if it is more complete, clearer, or better structured
  while still being factually aligned with the expected answer and properly answering the QUESTION.

Scoring rules (1 to 100):
- 90–100: Very close or better than the expected answer (high coverage and correctness, clearly answers the QUESTION).
- 70–89: Mostly correct, with good overlap and only minor omissions or issues, still clearly answers the QUESTION.
- 40–69: Partially correct, missing important details or containing some issues, or only partially answers the QUESTION.
- 1–39: Mostly incorrect, off-topic, severely incomplete, or fails to answer the QUESTION.

Output format (VERY IMPORTANT):
- Return ONLY a valid JSON object, with no surrounding text, explanations, comments, or code fences.
- The JSON must have exactly these keys:
    - "score": integer from 1 to 100
    - "is_better_than_expected": true or false

Example of the required output:
{{
  "score": 87,
  "is_better_than_expected": false
}}

Now evaluate:

QUESTION:
\"\"\"{question}\"\"\"

EXPECTED ANSWER:
\"\"\"{expected_answer}\"\"\"

CANDIDATE ANSWER:
\"\"\"{candidate_answer}\"\"\"
<|im_end|>
<|im_start|>assistant
""".strip()

def evaluate_with_llm(question: str, expected_answer: str, candidate_answer: str) -> Tuple[float, bool]:
    """
    Use an LLM judge to evaluate how close the candidate answer is to the expected answer.
    """
    system_prompt = (
        "You are a strict, careful evaluation model. "
        "Always follow the user instructions exactly and output ONLY valid JSON."
    )
    user_prompt = llm_evaluation_prompt(
        question=question,
        expected_answer=expected_answer,
        candidate_answer=candidate_answer,
    )

    raw_response = inference(system=system_prompt, user=user_prompt)

    try:
        data = json.loads(raw_response)
        score = float(data.get("score", 0.0))
        is_better = bool(data.get("is_better_than_expected", False))
    except Exception:
        score = 0.0
        is_better = False

    return score, is_better

def add_llm_scores(results: List[Dict[str, Any]]) -> None:
    """
    Add LLM evaluation scores to each result item.
    """
    for item in results:
        question = item.get("question", "") or ""
        expected_answer = item.get("expected_answer", "") or ""

        if not expected_answer.strip():
            continue

        for tech in RAG_TECHNIQUES:
            answer_key = f"{tech}_final_answer"
            score_key = f"{tech}_llm_score"
            better_key = f"{tech}_llm_is_better_than_expected"
            confused_key = f"{tech}_llm_confused"

            candidate = item.get(answer_key, "") or ""
            if not candidate.strip():
                item[score_key] = 0.0
                item[better_key] = False
                item[confused_key] = False
                continue

            try:
                score, is_better = evaluate_with_llm(
                    question=question,
                    expected_answer=expected_answer,
                    candidate_answer=candidate,
                )
                is_confused = (score != 100.0) and bool(is_better)
                
                item[score_key] = score
                item[better_key] = is_better
                item[confused_key] = is_confused
            except Exception as e:
                # Set error indicators when an exception occurs
                item[score_key] = "<|error|>"
                item[better_key] = "<|error|>"
                item[confused_key] = "<|error|>"
