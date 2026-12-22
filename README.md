# Task 1: Customer Support Reply Generator

A Python CLI prompt-engineering tool built with the **Groq SDK** (`openai/gpt-oss-120b`) and `python-dotenv` to draft customer support replies across multiple tones (**formal**, **friendly**, and **apologetic**), compare prompt variations, attach human-review/confidence flags, and log executions to `logs.jsonl`.

## Features

- **Multi-Tone Reply Drafting:** Generates customer support responses in `formal`, `friendly`, and `apologetic` tones from raw customer messages.
- **Prompt Variation Comparison:** Compares three prompt strategies side by side:
  - `v1_basic_zeroshot` — Direct zero-shot instruction baseline.
  - `v2_role_and_constraints` — Role-primed prompt with formatting and policy constraints.
  - `v3_structured_fewshot` — Few-shot examples with structured output expectations.
- **Human Review & Confidence Flags:** Flags ambiguous, high-risk, or low-confidence cases for human escalation.
- **Execution Logging:** Appends prompt, metadata, and model outputs to `logs.jsonl` for auditing and iteration.

## Project Structure

```text
task1_support_reply/
├── app.py              # CLI entry point, prompt variations, Groq API calls, logging
├── requirements.txt    # Python dependencies (groq, python-dotenv)
├── logs.jsonl          # JSONL execution log (generated/appended on runs)
├── README.md           # Project documentation
└── .env                # Local environment variables (DO NOT commit to Git)