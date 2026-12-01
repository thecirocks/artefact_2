import os
from dotenv import load_dotenv

load_dotenv()

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
#MODEL = "claude-sonnet-4-5-20250929"
MODEL = "claude-sonnet-4-6"
MAX_TOKENS = 1024
