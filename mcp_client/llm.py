from google import genai
from google.genai import types
import os
from pathlib import Path
from dotenv import load_dotenv
load_dotenv(Path(__file__).with_name(".env"))
api_key = os.getenv("GEMENI_API_KEY")
model = os.getenv("MODEL")
client = genai.Client(api_key=api_key)


def ask_llm(prompt):
    reponse = client.models.generate_content(model=model,contents=prompt)
    return reponse.text



