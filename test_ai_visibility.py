import pandas as pd
from visibility import run_visibility_tests

leads = pd.read_csv("leads.csv")

business_names = leads["business_name"].tolist()

results = run_visibility_tests(business_names)

for name, data in results.items():

    print("\nBusiness:", name)

    print("Mentions:", data["mentions"])

    print("Successful queries:", data["total_queries"])

    print("Failed queries:", data["failed_queries"])

    print("Visibility score:", data["visibility_score"])

    print("Observed visibility gap:",
          data["observed_visibility_gap"])

    print("Matched queries:", data["matched_queries"])

    print("-" * 60)
import json

with open(
    "visibility_results.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(results, file, indent=4)

print("\nVisibility results saved successfully.")