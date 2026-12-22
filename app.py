import os
import json
from datetime import datetime
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "openai/gpt-oss-120b"

PROMPT_VARIATIONS = {
    "v1_basic_zeroshot": """Write a polite customer support reply to this message in a {tone} tone.
Customer message: \"\"\"{message}\"\"\"
Also add a line at the end: Human Review Needed: YES/NO (reason).""",

    "v2_role_and_constraints": """You are a senior customer support specialist.
Draft a concise, empathetic reply in a {tone} tone.
Do not invent order details or refund dates.
End with: [CONFIDENCE: High/Medium/Low] | [HUMAN_REVIEW: YES/NO] | [REASON: brief reason]
Customer message: \"\"\"{message}\"\"\"""",

    "v3_structured_fewshot": """Convert the customer message into a draft reply in {tone} tone.
Format:
Reply: ...
Confidence: Medium
Human Review: YES
Reason: ...
Message: \"\"\"{message}\"\"\""""
}

def generate_reply(prompt: str) -> str:
    res = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.4,
        max_tokens=300,
    )
    return res.choices[0].message.content.strip()

def main():
    message = input("Customer message: ").strip()
    tone = input("Tone (formal/friendly/apologetic): ").strip().lower() or "formal"
    for name, tmpl in PROMPT_VARIATIONS.items():
        prompt = tmpl.format(tone=tone, message=message)
        try:
            out = generate_reply(prompt)
        except Exception as e:
            out = f"Error: {e}"
        print(f"\n--- {name} ---\n{out}")
        with open("logs.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps({"time": datetime.now().isoformat(), "tone": tone, "variation": name, "response": out}) + "\n")

if __name__ == "__main__":
    main()