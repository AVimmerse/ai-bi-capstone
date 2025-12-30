import os
from dotenv import load_dotenv

load_dotenv()

# Put keys in .env, not in code
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

DATA_PATH = os.getenv("DATA_PATH", "data/dataset.csv")

# Optional: for Streamlit
APP_TITLE = "InsightForge"
