import requests
from bs4 import BeautifulSoup


def scrape_website(url):
    try:
        headers = {
            "User-Agent": "ProspectIQ/1.0"
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=40
        )
        
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # Extract page title
        title = soup.title.get_text(strip=True) if soup.title else ""

        # Extract meta description
        meta = soup.find("meta", attrs={"name": "description"})
        description = meta.get("content", "") if meta else ""

        # Extract headings
        h1 = [
            tag.get_text(separator=" ", strip=True)
            for tag in soup.find_all("h1")
        ]

        h2 = [
            tag.get_text(separator=" ", strip=True)
            for tag in soup.find_all("h2")
        ]

        # Check for structured data
        schema = soup.find_all("script", type="application/ld+json")

        # Check for mobile viewport
        viewport = soup.find("meta", attrs={"name": "viewport"})
        # Additional SEO indicators
        canonical = soup.find("link", rel="canonical")

        images = soup.find_all("img")

        missing_alt = sum(
            1 for img in images
            if not img.get("alt", "").strip()
        )

        links = soup.find_all("a", href=True)

        has_phone_link = any(
            link["href"].startswith("tel:")
            for link in links
        )

        has_contact_form = bool(soup.find("form"))

        has_social_links = any(
            platform in link["href"].lower()
            for link in links
            for platform in ["facebook.com", "instagram.com", "linkedin.com"]
        )

        has_faq_heading = any(
            keyword in heading.lower()
            for heading in h1 + h2
            for keyword in ["faq", "frequently asked", "questions"]
        )
        # Remove unnecessary elements
        for tag in soup(["script", "style", "noscript"]):
            tag.decompose()

        text = soup.get_text(separator=" ", strip=True)

        text_lower = text.lower()

        has_reviews = any(
            word in text_lower
            for word in ["reviews", "testimonials"]
        )

        has_faq = any(
            word in text_lower
            for word in ["frequently asked questions", "faq", "roofing questions"]
        )

        has_cta = any(
            word in text_lower
            for word in ["free estimate", "request a quote", "request service", "contact us", "get a quote"]
        )

        has_local_content = "philadelphia" in text_lower
        has_https = response.url.startswith("https://")

        return {
            "status": "success",
            "url": response.url,
            "title": title,
            "description": description,
            "h1": h1,
            "h2": h2,
            "has_schema": bool(schema),
            "has_viewport": bool(viewport),
            "word_count": len(text.split()),
            "text": text[:20000],
            "has_reviews": has_reviews,
            "has_faq": has_faq,
            "has_cta": has_cta,
            "has_local_content": has_local_content,
            "has_https": has_https,
            "has_canonical": bool(canonical),
            "image_count": len(images),
            "missing_alt_count": missing_alt,
            "has_phone_link": has_phone_link,
            "has_contact_form": has_contact_form,
            "has_social_links": has_social_links,
            "has_faq_heading": has_faq_heading,
            "title_length": len(title),
            "description_length": len(description)
        }
        return {
            "status": "success",
            "url": response.url,
            "title": title,
            "description": description,
            "h1": h1,
            "h2": h2,
            "has_schema": bool(schema),
            "has_viewport": bool(viewport),
            "word_count": len(text.split()),
            "text": text[:20000]
        }

    except requests.exceptions.RequestException as e:
        return {
            "status": "failed",
            "url": url,
            "error": str(e)
        }