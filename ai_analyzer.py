import os
import json

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

from prompts import SYSTEM_PROMPT

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class ProspectAnalysis(BaseModel):
    website_gap_reason: str
    ai_gap_reason: str
    hook: str
    hook_source: str
    outreach_email: str
    prospect_brief: str


def analyze_business(business_name, website_data, scores):

    input_data = {
        "business_name": business_name,
        "website_data": website_data,
        "scores": scores
    }

    response = client.responses.parse(
        model="gpt-4.1-mini",
        input=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": json.dumps(input_data)
            }
        ],
        text_format=ProspectAnalysis
    )

    result = response.output_parsed

    if result is None:
        raise ValueError("AI did not return a valid analysis")

    return result.model_dump()