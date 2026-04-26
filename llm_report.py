from openai import OpenAI
from app.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def generate_report(anomalies):
    prompt = f"""
    You are an IoT anomaly detection expert.
    Analyze the anomalies and give root cause analysis.

    Data:
    {anomalies}

    Output:
    - Summary
    - Possible Causes
    - Recommendations
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content