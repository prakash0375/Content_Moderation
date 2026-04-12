import os
from google import genai

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def moderate_text(text: str) -> str:
    prompt = f"""
    Classify the following text into one of:
    approve, remove, flag_for_review, reduce_distribution.

    Text: "{text}"

    Only return one label.
    """

    try:
        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=prompt,
        )

        result = response.text.strip().lower()

        if "remove" in result:
            return "remove"
        if "flag" in result:
            return "flag_for_review"
        if "reduce" in result:
            return "reduce_distribution"

        return "approve"

    except Exception:
        return "approve"