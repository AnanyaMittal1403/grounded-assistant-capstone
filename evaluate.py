import json
from assistant import ask_assistant

def run_evaluation():
    with open("eval_dataset.json", "r") as f:
        dataset = json.load(f)

    results = []
    passed = 0
    total_in_tokens = 0
    total_out_tokens = 0
    total_cost = 0.0

    for item in dataset:
        output = ask_assistant(item["query"])
        is_pass = item["expected_keyword"].lower() in output["response"].lower()

        if is_pass:
            passed += 1

        total_in_tokens += output["input_tokens"]
        total_out_tokens += output["output_tokens"]
        total_cost += output["cost_usd"]

        results.append({
            "id": item["id"],
            "category": item["category"],
            "query": item["query"],
            "response": output["response"],
            "expected_keyword": item["expected_keyword"],
            "score": 1 if is_pass else 0,
            "status": "PASS" if is_pass else "FAIL",
            "tokens": output["input_tokens"] + output["output_tokens"],
            "cost_usd": output["cost_usd"]
        })

    summary = {
        "total_tests": len(dataset),
        "passed": passed,
        "failed": len(dataset) - passed,
        "accuracy_percent": round((passed / len(dataset)) * 100, 2),
        "total_input_tokens": total_in_tokens,
        "total_output_tokens": total_out_tokens,
        "total_cost_usd": round(total_cost, 6),
        "detailed_results": results
    }

    with open("eval_results.json", "w") as f:
        json.dump(summary, f, indent=2)

    print(f"Evaluation Complete! Score: {passed}/{len(dataset)} ({summary['accuracy_percent']}%)")
    print(f"Total Tokens: {total_in_tokens + total_out_tokens} | Total Cost: ${summary['total_cost_usd']}")

if __name__ == "__main__":
    run_evaluation()
