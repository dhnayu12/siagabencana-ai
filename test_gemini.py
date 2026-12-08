import os
from dotenv import load_dotenv
from google import genai

load_dotenv()  # baca API key dari file .env
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

jawaban = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Sebutkan 3 isi penting tas siaga bencana.",
)
print(jawaban.text)