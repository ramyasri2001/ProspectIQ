import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def search_web(query):

    response = client.responses.create(
        model="gpt-4.1-mini",
        tools=[{"type": "web_search"}],
        tool_choice="required",
        input=query
    )

    sources = []

    for item in response.output:
        if item.type == "message":
            for content in item.content:
                for annotation in getattr(
                    content, "annotations", []
                ):
                    if annotation.type == "url_citation":
                        sources.append({
                            "title": annotation.title,
                            "url": annotation.url
                        })

    return {
        "answer": response.output_text,
        "sources": sources
    }


def find_business_information(business_name):

    query = f"""
    Find publicly available information about
    {business_name} in Philadelphia, Pennsylvania.

    Identify:
    - Official website
    - Business services
    - Service areas
    - Business strengths
    - One specific fact useful for personalized outreach

    Provide reliable source URLs.
    Do not invent information.
    Distinguish official website content from
    third-party business listings.
    """

    return search_web(query)


def check_ai_visibility(query):

    return search_web(query)

SEARCH_QUERIES = [
    "Who are the best roofing contractors in Philadelphia PA?",
    "Which companies offer flat roof repair in Philadelphia?",
    "Recommend local roofing companies for roof replacement in Philadelphia.",
    "Who provides emergency roofing services in Philadelphia?",
    "What are the best roofing companies for South Philadelphia rowhomes?"
]

BUSINESS_ALIASES = {
    "Loonstyn Roofing": [
        "Loonstyn Roofing"
    ],
    "Philadelphia Quality Roofing": [
        "Philadelphia Quality Roofing"
    ],
    "Philly Roofing & Exterior Services": [
        "Philly Roofing & Exterior Services",
        "Philly Roofing and Exterior Services",
        "Philly Roofing LLC",
        "Philly Roofing"
    ],
    "Pace Roofing": [
        "Pace Roofing"
    ],
    "Top Tier Roofing": [
        "Top Tier Roofing",
        "Top Tier Philly"
    ]
}

def run_visibility_tests(business_names):

    results = {
        name: {
            "mentions": 0,
            "total_queries": 0,
            "matched_queries": [],
            "failed_queries": 0
        }
        for name in business_names
    }

    for query in SEARCH_QUERIES:

        print("\nTesting:", query)

        try:
            response = check_ai_visibility(query)
            answer = response["answer"].lower()

            for name in business_names:

                results[name]["total_queries"] += 1

                aliases = BUSINESS_ALIASES.get(name, [name])

                if any(alias.lower() in answer for alias in aliases):

                    results[name]["mentions"] += 1

                    results[name]["matched_queries"].append(
                        query
                    )

        except Exception as e:

            print("Search failed:", str(e))

            for name in business_names:
                results[name]["failed_queries"] += 1

    for name in business_names:

        mentions = results[name]["mentions"]
        total = results[name]["total_queries"]

        if total > 0:

            visibility = round(
                (mentions / total) * 100, 2
            )

            results[name]["visibility_score"] = visibility

            results[name]["observed_visibility_gap"] = (
                100 - visibility
            )

        else:

            results[name]["visibility_score"] = None
            results[name]["observed_visibility_gap"] = None

    return results