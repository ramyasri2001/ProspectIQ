from scraper import scrape_website
from scoring import score_website
from ai_analyzer import analyze_business

business_name = "Philadelphia Quality Roofing"

url = "https://philadelphiaqualityroofing.com/"

website_data = scrape_website(url)

scores = score_website(website_data)

analysis = analyze_business(
    business_name,
    website_data,
    scores
)

for key, value in analysis.items():
    print("\n" + key.upper())
    print(value)