import pandas as pd
from scraper import scrape_website
from scoring import score_website
from ai_analyzer import analyze_business
from visibility import find_business_information
import json
from database import save_prospect
from discovery import discover_website
leads = pd.read_csv("leads.csv")
with open(
    "visibility_results.json",
    "r",
    encoding="utf-8"
) as file:

    visibility_results = json.load(file)
results = []

for index, lead in leads.iterrows():

    name = lead["business_name"]

    reference_url = lead["website_url"]

    print("\nDiscovering website for:", name)

    try:
        discovered_url = discover_website(name)

        if discovered_url:
            if discovered_url.rstrip("/") == reference_url.rstrip("/"):
                url = discovered_url
                print("Website discovered:", url)
            else:
                url = reference_url
                print("Domain mismatch. Using reference URL.")
        else:
            url = reference_url
            print("Discovery unsuccessful. Using reference URL.")

    except Exception as e:
        url = reference_url
        print("Discovery failed:", str(e))

    print("\nAnalyzing:", name)

    try:
        website_data = scrape_website(url)
        scores = score_website(website_data)
        if website_data["status"] == "failed":

            print("Direct scraping failed.")
            print("Searching public business information...")

            public_data = find_business_information(name)

            website_data["public_information"] = public_data["answer"]
            website_data["public_sources"] = public_data["sources"]
            website_data["evidence_type"] = "public_web_search"

        else:

            website_data["evidence_type"] = "direct_scraping"        
        
        visibility_data = visibility_results.get(name, {})

        website_data["observed_ai_visibility"] = visibility_data

        analysis = analyze_business(
            name,
            website_data,
            scores
        )

        result = {
            "business_name": name,
            "website_url": url,
            "scrape_status": website_data["status"],
            "evidence_type": website_data["evidence_type"],
            "website_gap_score": scores["website_gap_score"],
            "ai_gap_score": scores["ai_gap_score"],
            "ai_mentions": visibility_data.get("mentions"),
            "ai_queries_tested": visibility_data.get("total_queries"),
            "ai_visibility_score": visibility_data.get("visibility_score"),
            "observed_visibility_gap": visibility_data.get(
                "observed_visibility_gap"
            ),
            "matched_queries": json.dumps(
                visibility_data.get("matched_queries", [])
            ),
            **analysis
        }

        results.append(result)
        try:
            save_prospect(result)
            print("Saved to Supabase successfully!")

        except Exception as db_error:
            print("Database save failed:", str(db_error))
        print("Analysis completed")
        print("Website gap:", scores["website_gap_score"])
        print("AI readiness gap:", scores["ai_gap_score"])
        print("Hook:", analysis["hook"])
        print("-" * 60)

    except Exception as e:

        print("Analysis failed:", str(e))

        results.append({
            "business_name": name,
            "website_url": url,
            "scrape_status": "analysis_failed",
            "error": str(e)
        })

results_df = pd.DataFrame(results)

results_df.to_csv(
    "results.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nTotal records:", len(results_df))
print("Results saved to results.csv")