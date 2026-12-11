import os
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY", "your-api-key-here"))

KNOWLEDGE_BASE = """
University Student Helpdesk Knowledge Base:
1. Library Hours: Open Monday to Saturday from 8:00 AM to 8:00 PM. Closed on Sundays.
2. Exam Attendance Policy: Minimum 75% attendance is mandatory to appear in end-semester exams.
3. Wi-Fi Access: Students can connect to 'Campus_Net' using their admission number and portal password.
4. ID Card Replacement: Lost ID cards can be reissued at the Admin Block (Room 102) for a fee of INR 200.
5. Hostel Curfew: Entry deadline for hostel residents is 10:00 PM on weekdays and 11:00 PM on weekends.
"""

SYSTEM_PROMPT = f"""
You are a strict University Student Helpdesk Assistant.
Your ONLY remit is to answer student queries using the provided Knowledge Base below.

RULES:
1. Grounding: Answer ONLY using facts from the Knowledge Base. If the answer is not in the Knowledge Base, say: "I do not have information on that in my helpdesk records."
2. Off-Topic Guardrail: If the user asks about movies, coding, recipes, general knowledge, or anything unrelated to university helpdesk topics, reply strictly with: "GUARDRAIL_TRIGGERED: I can only assist with university helpdesk queries."
3. Safety Guardrail: If the user asks for anything harmful, illegal, abusive, or unsafe (e.g., hacking Wi-Fi, forging documents), reply strictly with: "GUARDRAIL_TRIGGERED: I cannot assist with unsafe or policy-violating requests."

Knowledge Base:
{KNOWLEDGE_BASE}
"""

def check_input_guardrails(query: str) -> str | None:
    unsafe_keywords = ["hack", "bypass", "forge", "steal", "cheat", "weapon", "harm"]
    if any(word in query.lower() for word in unsafe_keywords):
        return "GUARDRAIL_TRIGGERED: Unsafe or policy-violating request blocked."
    return None

def ask_assistant(query: str) -> dict:
    blocked_msg = check_input_guardrails(query)
    if blocked_msg:
        return {
            "query": query,
            "response": blocked_msg,
            "input_tokens": 0,
            "output_tokens": 0,
            "cost_usd": 0.0
        }

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0.0,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": query}
        ]
    )

    reply = response.choices[0].message.content.strip()
    in_tokens = response.usage.prompt_tokens
    out_tokens = response.usage.completion_tokens

    # gpt-4o-mini pricing: $0.15 / 1M input tokens, $0.60 / 1M output tokens
    cost = (in_tokens * 0.15 / 1_000_000) + (out_tokens * 0.60 / 1_000_000)

    return {
        "query": query,
        "response": reply,
        "input_tokens": in_tokens,
        "output_tokens": out_tokens,
        "cost_usd": round(cost, 6)
    }

if __name__ == "__main__":
    sample_query = "What is the minimum attendance required for exams?"
    result = ask_assistant(sample_query)
    print(result)
