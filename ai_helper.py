import google.generativeai as genai

genai.configure(api_key="YOUR_API_KEY")

model = genai.GenerativeModel("gemini-2.5-flash")

def analyze_message(user_message):

    prompt = f"""
Analyze the user message.

Return EXACTLY in this format:

INTENT: intent_name
TASK: task_text

Available intents:
ADD_TASK
SHOW_TASKS
COMPLETE_TASK
DELETE_TASK
MARKET_NEWS

Message:
{user_message}
"""

    response = model.generate_content(prompt)

    return response.text

def parse_response(response):

    intent = ""
    task = ""

    lines = response.split("\n")

    for line in lines:

        if line.startswith("INTENT:"):
            intent = line.replace(
                "INTENT:",
                ""
            ).strip()

        elif line.startswith("TASK:"):
            task = line.replace(
                "TASK:",
                ""
            ).strip()

    return intent, task