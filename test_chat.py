import google.generativeai as genai
from config import GEMINI_API_KEY

print("API Key Loaded:", GEMINI_API_KEY is not None)

genai.configure(api_key=GEMINI_API_KEY)

try:
    model = genai.GenerativeModel("gemini-2.5-flash")

    print("Model Created")

    response = model.generate_content(
        "My laptop is running slow. Give troubleshooting steps."
    )

    print("Response Received")
    print(response.text)

except Exception as e:
    print("ERROR:")
    print(e)