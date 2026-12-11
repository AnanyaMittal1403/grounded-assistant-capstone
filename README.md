# Capstone: Grounded University Helpdesk Assistant

A grounded AI assistant built to answer university student queries strictly from an internal knowledge base, enforced with safety/off-topic guardrails, token/cost tracking, and an automated evaluation pipeline.

## Features & Design Decisions
1. **Strict Grounding:** Uses `temperature=0.0` and explicit system instructions so the assistant never hallucinates outside the provided knowledge base.
2. **Two-Layer Guardrails:**
   - **Pre-LLM Keyword Filter:** Immediately blocks unsafe or policy-violating queries (e.g., hacking, forging) at zero token cost.
   - **System Prompt Guardrail:** Rejects off-topic queries (e.g., recipes, sports) with a standardized `GUARDRAIL_TRIGGERED` response.
3. **Token & Cost Measurement:** Tracks exact prompt and completion tokens per request and computes USD cost based on `gpt-4o-mini` pricing (`$0.15/1M` input tokens, `$0.60/1M` output tokens).
4. **Automated Evaluation:** `evaluate.py` runs 8 test cases across in-topic, out-of-KB, off-topic, and unsafe categories and outputs scored results to `eval_results.json`.

## Project Structure
- `assistant.py` — Core grounded assistant, guardrails, and token/cost calculator.
- `eval_dataset.json` — 8 labeled test cases covering valid, off-topic, and unsafe inputs.
- `evaluate.py` — Script to run the evaluation suite and compute accuracy and cost.
- `eval_results.json` — Scored evaluation output and token/cost metrics.

## How to Run
1. Install dependencies:
   ```bash
   pip install openai
   ```
2. Set your OpenAI API key:
   ```bash
   export OPENAI_API_KEY="your-api-key"
   ```
3. Run the evaluation suite:
   ```bash
   python evaluate.py
   ```
