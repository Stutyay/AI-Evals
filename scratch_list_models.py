import os
from google import genai

os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY", "YOUR_API_KEY_HERE")

client = genai.Client()
for model in client.models.list():
    print(model.name)
