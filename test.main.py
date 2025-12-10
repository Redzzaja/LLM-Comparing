import os
from dotenv import load_dotenv

load_dotenv()
print("ENV KEY:", os.getenv("OPENROUTER_API_KEY"))
