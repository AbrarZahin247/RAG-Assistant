# core/openai_client.py

from openai import OpenAI
from core.config import settings

# OpenAI client using API key from settings (.env)
client = OpenAI(api_key=settings.openai_api_key)
