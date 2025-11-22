# results-enhanced-overview

## Global Overview
- **records**: Total number of records processed
- **inference_calls**: Total number of inference API calls made
- **total_pipeline_time**: End-to-end pipeline execution time
    - **total**: Cumulative time across all records
    - **avg_per_record**: Average time per record
- **inference_time**: Time spent on model inference
    - **total**: Cumulative inference time
    - **avg_per_call**: Average time per inference call
    - **avg_per_record**: Average inference time per record
- **query_string_time**: Time spent on query string processing
    - **total**: Cumulative query string time
    - **avg_per_record**: Average time per record

## Pipeline Time by K
Array of performance metrics grouped by k parameter value:
- **k**: Parameter value
- **total**: Total pipeline time for this k value
- **avg_per_record**: Average time per record
- **records**: Number of records processed

## RAG Techniques
Array of performance metrics for different RAG retrieval strategies:
- **name**: RAG technique identifier
- **rag_time**: Time spent on retrieval operations
    - **total**: Cumulative retrieval time
    - **avg_per_record**: Average retrieval time per record
- **inference_time**: Time spent on inference for this technique
    - **total**: Cumulative inference time
    - **avg_per_record**: Average inference time per record
- **pipeline_total**: Total pipeline time including retrieval and inference
    - **total**: Cumulative pipeline time
    - **avg_per_record**: Average pipeline time per record

## Fastest Questions
Array of questions with shortest execution times:
- **id**: Question identifier
- **total_time**: Execution time for this question

## Slowest Questions
Array of questions with longest execution times:
- **id**: Question identifier
- **total_time**: Execution time for this question

# results-enhanced

## Result Record

- **id**: Unique identifier for the question record
- **question**: The input question text
- **expected_answer**: The ground truth answer for evaluation
- **k**: Number of retrieved documents used in RAG
- **query_string**: Processed query string used for retrieval
- **query_string_time_secs**: Time spent processing the query string

## Retrieval Results (by technique)
Each RAG technique has:
- **{technique}_retrieved_ids**: Array of document IDs retrieved
- **{technique}_final_answer**: Generated answer using this technique
- **{technique}_inference_time_secs**: Time spent on model inference
- **{technique}_rag_time_secs**: Time spent on retrieval operations

Techniques: `default`, `mmr`, `max_means`, `max_min`

## Evaluation Metrics (by technique)
Each technique has:
- **{technique}_rougeL**: ROUGE-L similarity score with expected answer
- **{technique}_cosine**: Cosine similarity score with expected answer
- **{technique}_score**: Combined evaluation score (rogue + cosine)
- **{technique}_llm_score**: LLM-based quality score (0-100)
- **{technique}_llm_is_better_than_expected**: Whether answer is better than ground truth according to LLM (qwen 2.5)
- **{technique}_llm_confused**: Whether LLM showed confusion in response (didn't grade 100, and said R.A.G. answer was better than ground truth)

Techniques: `default`, `mmr`, `max_means`, `max_min`
