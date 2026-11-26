"""Week 3 Assignment: my first API call, with token count and estimated cost."""

import json
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

SYSTEM_PROMPT = "You are a friendly tutor who explains ideas in simple words."
USER_PROMPT = "Explain what an API is in three sentences, for a first-year student."
load_dotenv()
KEY_NAME = os.getenv("KEY_NAME", "")
BASE_URL = os.getenv("BASE_URL", "")
MODEL = os.getenv("MODEL", "")
prices_json = os.getenv("PRICES", "")

missing_settings = [
    name
    for name, value in (
        ("KEY_NAME", KEY_NAME),
        ("BASE_URL", BASE_URL),
        ("MODEL", MODEL),
        ("PRICES", prices_json),
    )
    if not value
]

if missing_settings:
    sys.exit(f"Error: Missing settings in .env: {', '.join(missing_settings)}.")

try:
    PRICES = json.loads(prices_json)
except json.JSONDecodeError as error:
    sys.exit(f"Error: PRICES in .env must be valid JSON: {error}")

if not isinstance(PRICES, dict):
    sys.exit("Error: PRICES in .env must be a JSON object.")

api_key = os.getenv(KEY_NAME)
if not api_key:
    sys.exit(f"Error: {KEY_NAME} not found. Put it in a .env file next to this script.")

#  Create the client (same library, different base URL for Gemini)
client = OpenAI(api_key=api_key, base_url=BASE_URL)

#  Send one chat-completion request: system message + user message
try:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": USER_PROMPT},
        ],
    )
except Exception as error:  # e.g. 401 bad key, 429 quota, model not found
    sys.exit(f"API call failed: {error}")

#  Print the answer (it lives in the first choice)
print("Answer:")
print(response.choices[0].message.content)
print()

# 5. Read the token counts from the usage object and work out the cost
usage = response.usage
print(f"Model: {MODEL}")

if usage is None:
    print("This model did not return token counts. Try another model.")
else:
    input_tokens = usage.prompt_tokens
    output_tokens = usage.completion_tokens
    total_tokens = usage.total_tokens

    print(f"Input tokens: {input_tokens}")
    print(f"Output tokens: {output_tokens}")
    print(f"Total tokens: {total_tokens}")

    if MODEL in PRICES:
        input_price, output_price = PRICES[MODEL]
        # cost = (input x input price + output x output price) / 1,000,000
        cost = (input_tokens * input_price + output_tokens * output_price) / 1_000_000
        print(
            f"Estimated paid-tier cost: ${cost:.6f} "
            f"(about ${cost * 1000:.2f} per 1,000 calls)"
        )
        print("Real cost on the free tier: $0")
    else:
        print(f"No price listed for {MODEL}. Add it to the PRICES dictionary.")
        