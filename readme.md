# ⚡ SmartPower Advisor

An AI assistant that helps Karachi households understand their K-Electric bill, save units and plan a solar system.
Built for **CodeStorm — Hack Day Karachi** (track: *Power at Home*).

## Problem
Slab jumps, protected vs. unprotected limits, peak hours and taxes make electricity bills hard to understand, and choosing a solar size is harder still.

## Features
- 📄 Bill analysis from a photo or PDF
- 📊 Slab danger zone and practical steps to save units
- ☀️ Solar / UPS size, estimated cost and monthly savings
- 🧮 Calculations using Gemini code execution
- 🗣️ English, Urdu and Roman Urdu replies
- 💬 Chat history in the sidebar

## Tech Stack
Python, Streamlit, Google Gemini API (`google-genai`)

## Project Structure
| File | Purpose |
|---|---|
| `app.py` | Streamlit interface |
| `model.py` | Model rules, Gemini calls, retry and fallback |
| `requirements.txt` | Dependencies |

## Run Locally
1. `pip install -r requirements.txt`
2. Create `.streamlit/secrets.toml` with `GEMINI_API_KEY = "your-key"`
3. `streamlit run app.py`

## Limitations
- Tariffs and solar prices are estimates. Confirm with your bill and an installer.
- Uploaded files are sent to Google Gemini. Hide personal details first.
- Chat history is temporary and resets when the app restarts.