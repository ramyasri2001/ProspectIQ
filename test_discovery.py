import pandas as pd
from discovery import discover_website

leads = pd.read_csv("leads.csv")

for name in leads["business_name"]:

    print("\nBusiness:", name)

    website = discover_website(name)

    print("Discovered website:", website)

    print("-" * 50)