from dotenv import load_dotenv
from openai import AzureOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_version="2024-02-15-preview"
)

def analyze_feedback_llm(feedback):
    prompt = f"""
Analyze the following customer feedback and extract insights in JSON.

Feedback:
"{feedback}"

Return JSON with:
- sentiment
- themes
- complaints
- improvement_suggestions
"""

    response = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    return response.choices[0].message.content
