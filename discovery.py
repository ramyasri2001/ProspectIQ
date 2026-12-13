import re

from visibility import search_web
from urllib.parse import urlparse


BLOCKED_DOMAINS = [
    "google.com",
    "facebook.com",
    "yelp.com",
    "linkedin.com",
    "bbb.org",
    "instagram.com",
    "angi.com",
    "prosgrade.com",
    "rooferid.com",
    "houzz.com",
    "yellowpages.com",
    "mapquest.com",
    "homeadvisor.com"
]


def get_domain(url):
    return urlparse(url).netloc.lower().removeprefix("www.")


def discover_website(business_name):

    query = f"""
    Find the official company-owned website for
    {business_name} in Philadelphia, Pennsylvania.

    Verify that the website belongs to the roofing
    company itself, not a third-party directory.

    Exclude review platforms, business directories,
    social media and Google Maps.

    Return only the official homepage URL.

    If no reliable official website is found,
    return NOT_FOUND.
    """

    result = search_web(query)

    answer = result["answer"].strip()


    if answer.upper() == "NOT_FOUND":
        return None

    urls = re.findall(
        r'https?://[^\s<>()\[\]"]+',
        answer
    )

    source_domains = {
        get_domain(source["url"])
        for source in result["sources"]
    }

    for url in urls:

        url = url.rstrip(".,;")
        domain = get_domain(url)

        if not domain:
            continue

        if any(
            domain == blocked
            or domain.endswith("." + blocked)
            for blocked in BLOCKED_DOMAINS
        ):
            continue

        parsed = urlparse(url)

        if domain in source_domains:
            return f"{parsed.scheme}://{parsed.netloc}/"

        if domain in answer.lower():
            return f"{parsed.scheme}://{parsed.netloc}/"

    return None