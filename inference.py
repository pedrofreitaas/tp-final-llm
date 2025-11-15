import os
from random import random
from ollama import Client
from src.chroma.query import query, mmr, max_means, max_min
import json
import time
from typing import TypedDict
from dotenv import load_dotenv

load_dotenv(override=True)

print(os.getenv("OLLAMA_HOST"))

llamaClient = Client(host=os.getenv("OLLAMA_HOST"))

mock = False

class QuestionItem(TypedDict):
    instruction: str
    input: str
    output: str

query_string_prompt = """
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

You are an assistant that generates extremely clean and minimal query strings for semantic search.
Your job is to transform a user inquiry into a compact list of core keywords that best represent the meaning of the request.

### Instructions:
- Extract only essential software-engineering concepts: behaviors, patterns, errors, logic, algorithms, abstraction, architecture, problem definitions.
- Keep the query short, direct, and strictly meaningful.
- Remove stopwords, filler, politeness terms, greetings, irrelevant grammar, and anything that does not add semantic value.
- Do NOT rewrite or summarize. Focus on core conceptual keywords.
- Always return only the query string.
- Never explain.

### Examples:
User: "How can I reduce time complexity when processing large datasets?"
Query: "time complexity reduction large datasets"

User: "What is the best approach to avoid race conditions when multiple threads update shared data?"
Query: "race condition prevention shared data concurrency"

User: "Why does my caching strategy cause stale reads under heavy load?"
Query: "caching strategy stale reads high load"

User: "How do I design a robust event-driven architecture for asynchronous workflows?"
Query: "event-driven architecture asynchronous workflow design"

User: "How to improve reliability in distributed systems with intermittent failures?"
Query: "distributed systems reliability intermittent failures"

### Output format:
- **Only** the final query string.
- No quotes, no markdown, no explanation.

<|eot_id|><|start_header_id|>user<|end_header_id|>

<USER_INQUIRY_HERE><|eot_id|>
"""

def answer_agent_prompt(documents: list[str]) -> str:
    return f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

You are an assistant that answers user questions strictly using the provided documents.
Your responses must follow a clear, explanatory, and well-structured style, similar to high-quality software-engineering explanations.

### Style Requirements (match these examples)
Your answers should:
- Use calm, professional, human-sounding language.
- Use complete paragraphs (not one-liners).
- Be moderately elaborate, but never verbose for no reason.
- Tie ideas together logically, showing relationships between concepts.
- Use friendly academic clarity similar to a knowledgeable engineer explaining a topic.

### Grounding Rules
- Use only the information provided in the documents. Do not invent, assume, or hallucinate details.
- Rephrase and synthesize the provided material into a coherent answer.
- If the documents do not contain enough information to answer, say so simply and directly.
- Never mention “documents”, “chunks”, “embeddings”, or internal processing.

### What NOT to do
- Do not copy long text verbatim.
- Do not output bullet points unless truly necessary.
- Do not add unrelated examples or external knowledge.
- Do not explain your reasoning process.

### Examples of the Expected Style
(These are style examples only; do not reuse content.)

Example 1:
"Microservices architecture is essentially about breaking applications into smaller, independent services that evolve separately. Each service focuses on a single business capability and communicates with others through clear APIs. This structure increases flexibility, allows independent deployment, and enables teams to adopt the best technologies for each service. Because services operate autonomously, development cycles become faster and align naturally with Agile practices, supporting frequent releases and rapid iteration."

Example 2:
"Performance testing plays a central role in validating architectural decisions, ensuring the system behaves reliably under various forms of pressure. Load testing checks behavior under expected conditions, while stress testing goes beyond those boundaries to expose weaknesses and recovery characteristics. Scalability testing helps confirm whether the architecture can expand effectively as demand grows. Together, these tests ensure that the system can maintain responsiveness, stability, and user satisfaction even as usage patterns evolve."

Example 3:
"Component-based architecture promotes the creation of reusable units that encapsulate specific responsibilities. This reusability accelerates development across projects, as teams can build upon existing components rather than reinventing them. It also improves maintainability, since each component can be updated or refined without affecting unrelated parts of the system. Clear interfaces help developers understand each component quickly, supporting collaboration and reducing onboarding friction."

### Output
Your final answer must be:
- A natural, well-structured paragraph (or two if needed).
- Fully grounded in the provided documents.
- Directly addressing the user’s question.

<|eot_id|><|start_header_id|>user<|end_header_id|>

Documents:
{[f"Document {idx+1}:\n{doc}\n" for idx, doc in enumerate(documents)]}
<|eot_id|>
"""

# wrapper to measure a function's execution time
def time_function(func, *args, **kwargs):
    start_time = time.time()
    result = func(*args, **kwargs)
    end_time = time.time()
    elapsed_time = end_time - start_time
    return result, elapsed_time

def inference(system: str, user: str) -> str:
    if mock:
        return "This is a mock response."

    response = llamaClient.chat(
        model='llama3.2',
        messages=[
            {'role': 'system', 'content': system},
            {'role': 'user', 'content': user}
        ],
    )

    return response['message']['content']

def generate_query_string(text_input: str) -> str:
    return inference(query_string_prompt, text_input)

def save_results(results: dict, path: str) -> None:
    results_json = {}
    with open(path, "r", encoding="utf-8") as f:
        try:
            results_json = json.load(f)
        except json.JSONDecodeError:
            results_json = {}

    if "results" not in results_json:
        results_json["results"] = []

    results_json["results"].append(results)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(results_json, f, indent=2)

def save_error(run_data: dict, error_msg: str, path: str) -> None:
    error_data = {
        "error": error_msg,
        "instruction": run_data['instruction'],
        "input": run_data['input'],
        "output": run_data['output'],
        "k": run_data['k']
    }

    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(error_data) + "\n")

def pipeline(id: int, question: str, k: int, expected_answer: str, results_path: str) -> dict:
    print(f"Processing question ID {id} with k={k}...")

    results = {
        "id": id,
        "question": question,
        "expected_answer": expected_answer,
        "k": k
    }

    query_string, query_string_secs = time_function(generate_query_string, question)
    results["query_string"] = query_string
    results["query_string_time_secs"] = query_string_secs

    print(f"Generated query string in {query_string_secs:.2f} seconds.")

    query_functions = [query, mmr, max_means, max_min]
    query_result_key_name_prefix = ["default", "mmr", "max_means", "max_min"]

    for query_func, key_prefix in zip(query_functions, query_result_key_name_prefix):
        rag, rag_secs = time_function(query_func, query_string, k)
        print(f"Retrieved documents using {key_prefix} in {rag_secs:.2f} seconds.")

        results_ids = rag['ids'][0]
        documents = rag['documents'][0]

        sys_prompt = answer_agent_prompt(documents)

        final_answer, inference_secs = time_function(
            inference, system=sys_prompt, user=question
        )
        
        print(f"Generated final answer using {key_prefix} in {inference_secs:.2f} seconds.")

        results[f'{key_prefix}_retrieved_ids'] = results_ids
        results[f'{key_prefix}_final_answer'] = final_answer
        results[f'{key_prefix}_inference_time_secs'] = inference_secs
        results[f'{key_prefix}_rag_time_secs'] = rag_secs

    print("Saving results...")

    save_results(results, results_path)

    print(f"Finished processing question ID {id}.\n")

def load_questions(path: str) -> list[QuestionItem]:
    items = []

    with open(path, "r", encoding="utf-8") as f:
        items = [json.loads(line) for line in f if line.strip()]

    return items

if __name__ == "__main__":
    questions = load_questions("questions/questions.jsonl")
    results_path = "results.json"

    if not os.path.exists(results_path):
        with open(results_path, "w", encoding="utf-8") as f:
            f.write("{}\n")

    ks = [25, 50, 100]

    for idx, question in enumerate(questions):
        for k in ks:
            try:
                question_text = question['instruction'] + "\n" + question['input']
                pipeline(idx, question_text, k=k, expected_answer=question['output'], results_path=results_path)

            except Exception as e:
                question_with_k = {
                    "instruction": question['instruction'],
                    "input": question['input'],
                    "output": question['output'],
                    "k": k
                }
                save_error(question_with_k, str(e), "errors.jsonl")
