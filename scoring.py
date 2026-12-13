WEBSITE_WEIGHTS = {
    "title": 10,
    "description": 10,
    "h1": 5,
    "has_reviews": 10,
    "has_cta": 10,
    "has_local_content": 5,
    "has_viewport": 5,
    "has_https": 5,
    "has_canonical": 10,
    "has_phone_link": 10,
    "has_contact_form": 10,
    "image_alt_quality": 10
}

AI_WEIGHTS = {
    "has_schema": 25,
    "has_faq_heading": 25,
    "has_local_content": 15,
    "has_reviews": 15,
    "description": 10,
    "has_social_links": 10
}

GAP_LABELS = {
    "title": "Page title not detected",
    "description": "Meta description not detected",
    "h1": "Main heading not detected",
    "has_reviews": "Review or testimonial references not detected",
    "has_cta": "Clear call to action not detected",
    "has_local_content": "Philadelphia-specific content not detected",
    "has_viewport": "Mobile viewport tag missing",
    "has_https": "HTTPS not detected",
    "has_canonical": "Canonical URL not detected",
    "has_phone_link": "Clickable phone number not detected",
    "has_contact_form": "Homepage contact form not detected",
    "image_alt_quality": "More than 20% of images lack non-empty alt text",
    "has_schema": "JSON-LD structured data not detected",
    "has_faq_heading": "FAQ-style heading not detected",
    "has_social_links": "Social media links not detected"
}


def calculate_gap(data, weights):
    score = 0
    gaps = []

    for field, weight in weights.items():
        if not data.get(field):
            score += weight
            gaps.append(GAP_LABELS.get(field, field))

    return score, gaps


def score_website(data):

    if data["status"] != "success":
        return {
            "website_gap_score": None,
            "website_gaps": ["Website could not be accessed"],
            "ai_gap_score": None,
            "ai_gaps": ["Insufficient website data"]
        }

    data = data.copy()

    # Check image alt text quality
    image_count = data.get("image_count", 0)
    missing_alt = data.get("missing_alt_count", 0)

    if image_count > 0:
        missing_ratio = missing_alt / image_count
        data["image_alt_quality"] = missing_ratio <= 0.20
    else:
        data["image_alt_quality"] = True

    website_score, website_gaps = calculate_gap(
        data, WEBSITE_WEIGHTS
    )

    ai_score, ai_gaps = calculate_gap(
        data, AI_WEIGHTS
    )

    return {
        "website_gap_score": website_score,
        "website_gaps": website_gaps,
        "ai_gap_score": ai_score,
        "ai_gaps": ai_gaps
    }