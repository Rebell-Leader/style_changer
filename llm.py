import os

from openai import AzureOpenAI
from dotenv import load_dotenv

load_dotenv()

endpoint = "https://famai-open-ai.openai.azure.com/"

model_name = "gpt-4.1"

deployment = "gpt-41_interviews_2508"

subscription_key = os.getenv("OPENAI_API_KEY")

api_version = "2024-12-01-preview"

client = AzureOpenAI(

    api_version=api_version,

    azure_endpoint=endpoint,

    api_key=subscription_key,

)
