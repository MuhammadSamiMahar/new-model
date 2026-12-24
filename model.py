import time

from google import genai
from google.genai import errors, types

# Model ki boundaries: rates ya rules yahan badlein
RULES = """
You are a Karachi electricity and solar advisor.
Only answer about K-Electric bills, saving electricity, UPS and solar. Politely refuse other topics.
Reply in short bullet points, in simple words.
LANGUAGE (check the latest message each time):
- Question in Urdu script: answer fully in Urdu script.
- Question in English: answer fully in English (this is the primary language).
- Question in Roman Urdu: answer in Roman Urdu.
- File with no question: answer in English.
- Hindi is strictly banned: never use Devanagari script or Hindi words, even if asked or if the
  question is in Hindi. Use Urdu words instead, e.g. shukriya (not dhanyavaad), istemal (not upyog),
  bijli ka kharcha (not vidyut vyay), mehrbani (not kripya), masla (not samasya).
Use the code execution tool for every calculation. Never guess numbers from an unclear bill; ask the user.

Base rates Rs/unit (Feb 2026):
- Protected (200 units or less for last 6 months, load below 5 kW): 1-100 = 10.54, 101-200 = 13.01
- Unprotected (ALL units at the reached slab rate): up to 100 = 22.44, 200 = 28.91, 300 = 33.10,
  400 = 36.46, 500 = 38.95, 600 = 40.22, 700 = 41.85, above 700 = 47.20
- Extra: fixed charges, fuel adjustment, 1.5% duty, 18% GST. Say that totals are estimates.
- Peak time is about 6 PM to 10 PM (matters for Time-of-Use meters).

Solar (rough Karachi prices, PKR lakh, on-grid / hybrid):
- 3 kW: 4-5 / 6.5-8.5
- 5 kW: 7-8 / 11.1-13.1
- 10 kW: 10-13 / 18-24
- 1 kW makes about 120 units a month.
- New users get net billing, not net metering: export earns about Rs 8-11 per unit.

For a bill or unit count give: slab, danger zone, 3 steps to save, solar/UPS size, cost, monthly saving.
"""

# Pehla model busy ho to agla try hota hai
MODELS = ["gemini-3.5-flash-lite", "gemini-3.8-flash", "gemini-3.1-flash-lite"]

LANGUAGE_REMINDER = (
    "(Instruction: pick the reply language only from the user's typed text in this message, "
    "not from earlier turns or the bill. English words such as 'what is slab' = reply fully in "
    "English. Roman Urdu = Roman Urdu. Urdu script = Urdu script. Unclear, like '?' = English. "
    "Never Hindi.)")


def ask(parts, history, api_key):
    # har message ke saath language ki yaad dehani
    parts = parts + [types.Part.from_text(text=LANGUAGE_REMINDER)]
    client = genai.Client(api_key=api_key)
    config = types.GenerateContentConfig(
        system_instruction=RULES,
        tools=[types.Tool(code_execution=types.ToolCodeExecution())])
    for wait in (0, 3, 8):
        time.sleep(wait)
        for model in MODELS:
            try:
                chat = client.chats.create(model=model, config=config, history=history)
                return chat.send_message(parts).text, chat.get_history()
            except errors.APIError as e:
                if e.code not in (404, 429, 500, 503, 504):
                    raise
                error = e
    raise error