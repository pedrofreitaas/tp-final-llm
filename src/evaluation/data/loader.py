import json
from typing import List, Dict, Any

def load_results(path: str) -> List[Dict[str, Any]]:
    """Load the JSON file and return the list of result items."""
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["results"]

def save_results(path: str, results: List[Dict[str, Any]]) -> None:
    """Save the enhanced results to a JSON file."""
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