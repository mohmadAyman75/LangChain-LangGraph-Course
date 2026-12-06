"""All settings in one place. Values come from the .env file, never from the code."""

import os

from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
MAX_ROUNDS = int(os.getenv("MAX_ROUNDS", "3"))
MIN_JOB_KEYWORDS = 2
