import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
app_env = os.getenv("APP_ENV")

print("API Key exists:", api_key is not None)
print("Environment:", app_env)