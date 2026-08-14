



# Question 5


import json
from openai import OpenAI

client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")
MODEL = "qwen3-0.6b"


def try_parse_json(text):
    """Given helper - returns the parsed object, or None if invalid JSON."""
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return None


def ask_llm(prompt: str, system: str) -> str:
    """Send one chat completion (system + user message), return reply text."""
    response = client.chat.completions.create(
        model=MODEL,
        temperature=0,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ],
    )
    # Only message.content is used; LM Studio's reasoning_content is ignored.
    return response.choices[0].message.content


def build_prompt(text: str) -> str:
    return (
        "Extract the movie review information from the text below and reply "
        "with ONLY a single JSON object and nothing else - no explanation, "
        "no markdown code fences, no extra text.\n\n"
        "The JSON object must have exactly these 3 keys:\n"
        '  "title": string, the movie title\n'
        '  "rating": integer from 1 to 10\n'
        '  "sentiment": either "positive" or "negative"\n\n'
        f'Review: "{text}"\n\n'
        'Example output format: {"title": "Dune", "rating": 9, "sentiment": "positive"}'
    )


SYSTEM_PROMPT = (
    "You are a strict JSON extraction engine. You always reply with a "
    "single valid JSON object and nothing else."
)


def extract_review(text: str) -> dict:
    prompt = build_prompt(text)
    reply = ask_llm(prompt, SYSTEM_PROMPT)
    return try_parse_json(reply)


def check_review(d) -> str:
    """Return a precise error message, or '' if d is a valid review dict."""
    if d is None:
        return "reply was not valid JSON"

    if not isinstance(d, dict):
        return "reply was valid JSON but not a JSON object"

    expected_keys = {"title", "rating", "sentiment"}
    if set(d.keys()) != expected_keys:
        return f"keys must be exactly {sorted(expected_keys)}, got {sorted(d.keys())}"

    title = d["title"]
    if not isinstance(title, str) or title.strip() == "":
        return "title must be a non-empty string"

    rating = d["rating"]
    if isinstance(rating, bool) or not isinstance(rating, int) or not (1 <= rating <= 10):
        return "rating must be an integer between 1 and 10"

    sentiment = d["sentiment"]
    if sentiment not in ("positive", "negative"):
        return 'sentiment must be "positive" or "negative"'

    return ""


def extract_with_retry(text: str, max_attempts: int = 3) -> dict:
    prompt = build_prompt(text)
    error = ""

    for attempt in range(1, max_attempts + 1):
        if attempt > 1:
            # build a corrective follow-up prompt that quotes the error
            prompt = (
                f"{build_prompt(text)}\n\n"
                f"Your previous reply was invalid: {error}\n"
                "Reply again with ONLY a corrected JSON object that fixes this problem."
            )

        reply = ask_llm(prompt, SYSTEM_PROMPT)
        parsed = try_parse_json(reply)
        error = check_review(parsed)

        if error == "":
            return parsed

    print(f"Error: could not extract a valid review for '{text}' "
          f"after {max_attempts} attempts (last error: {error}).")
    return None



# Demo


REVIEWS = [
    "Saw Dune yesterday - absolutely loved it, easily 9/10!",
    "Barbie was ok I guess. 6 out of 10",
    "Oppenheimer blew me away, gave it a seven honestly maybe higher.",
    "Waste of two hours, Morbius was terrible. 2/10 at best.",
    "The Batman had amazing visuals, would give it a solid 8 out of 10.",
]

if __name__ == "__main__":
    results = []
    for review_text in REVIEWS:
        result = extract_with_retry(review_text)
        if result is not None:
            results.append(result)

    print(f"\n{'Title':<15} {'Rating':<8} {'Sentiment':<10}")
    print("-" * 35)
    for r in results:
        print(f"{r['title']:<15} {r['rating']:<8} {r['sentiment']:<10}")

    positive = sum(1 for r in results if r["sentiment"] == "positive")
    negative = sum(1 for r in results if r["sentiment"] == "negative")
    print(f"\nPositive: {positive}, Negative: {negative}, Failed: {len(REVIEWS) - len(results)}")




# --- Real transcript ---
# Prompt:
# Extract the movie review information from the text below and reply with ONLY
# a single JSON object and nothing else - no explanation, no markdown code
# fences, no extra text.
# The JSON object must have exactly these 3 keys:
#   "title": string, the movie title
#   "rating": integer from 1 to 10
#   "sentiment": either "positive" or "negative"
# Review: "Saw Dune yesterday - absolutely loved it, easily 9/10!"
# Example output format: {"title": "Dune", "rating": 9, "sentiment": "positive"}
#
# Raw reply:
# {"title": "Dune", "rating": 9, "sentiment": "positive"}




# Bonus (+5 P): temperature=0 vs temperature=1.5 retry/failure comparison

def run_bonus_experiment():
    import random
 
    def extract_with_retry_at_temp(text, temperature, max_attempts=3):
        nonlocal_prompt = build_prompt(text)
        error = ""
        retries_used = 0
        for attempt in range(1, max_attempts + 1):
            prompt = nonlocal_prompt
            if attempt > 1:
                retries_used += 1
                prompt = (
                    f"{nonlocal_prompt}\n\nYour previous reply was invalid: {error}\n"
                    "Reply again with ONLY a corrected JSON object that fixes this problem."
                )
            response = client.chat.completions.create(
                model=MODEL,
                temperature=temperature,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt},
                ],
            )
            reply = response.choices[0].message.content
            parsed = try_parse_json(reply)
            error = check_review(parsed)
            if error == "":
                return retries_used, True
        return retries_used, False
 
    for temperature in (0, 1.5):
        total_retries = 0
        failures = 0
        for review_text in REVIEWS:
            retries, ok = extract_with_retry_at_temp(review_text, temperature)
            total_retries += retries
            if not ok:
                failures += 1
        print(f"temperature={temperature}: total retries={total_retries}, failures={failures}")
