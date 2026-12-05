import google.generativeai as genai
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

chat = model.start_chat(history=[])

SYSTEM_PROMPT = """You are Jarvis, a smart personal AI assistant for a computer science student named Karmanya. 
Keep all responses short, conversational and spoken naturally. 
Never use bullet points, markdown, asterisks or formatting. 
Respond in plain sentences only, as if speaking out loud.
Maximum 2-3 sentences per response."""

def ask_ai(prompt):
    try:
        response = chat.send_message(f"{SYSTEM_PROMPT}\n\nUser: {prompt}")
        return response.text
    except Exception as e:
        return "I ran into an issue, please try again."