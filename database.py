import os

from datetime import datetime, timezone
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase = create_client(url, key)


def save_prospect(prospect):

    data = prospect.copy()

    data["updated_at"] = datetime.now(
        timezone.utc
    ).isoformat()

    response = supabase.table("prospects").upsert(
        data,
        on_conflict="business_name"
    ).execute()

    return response.data


def get_prospects():

    response = supabase.table(
        "prospects"
    ).select("*").execute()

    return response.data
