# ProspectIQ

AI-Powered Lead Generation & Business Intelligence

Developed by Ramyasri Kanugula for the Momentum Digital
technical assessment.

## Project Overview

ProspectIQ is an AI-powered lead generation tool that
analyzes local businesses, identifies website improvement
opportunities, evaluates AI search readiness, and generates
personalized sales outreach.

The initial implementation focuses on five roofing
businesses in Philadelphia, Pennsylvania.

## Features

- Automated website scraping
- Public web search fallback for inaccessible websites
- Configurable website gap scoring
- AI search readiness scoring
- Observed AI search visibility testing
- Personalized sales hooks with source URLs
- Three-line outreach emails
- One-page prospect briefs
- Automatic Supabase database storage
- Interactive Streamlit dashboard
- CSV and JSON exports
- Automated business website discovery
- Website URL validation and reference fallback

## Technology Stack

- Python
- OpenAI API
- BeautifulSoup
- Requests
- Pandas
- Pydantic
- Supabase / PostgreSQL
- Streamlit
- Altair
- Git and GitHub

## Architecture

Business Input (CSV)
        |
Website Scraping / Web Search Fallback
        |
Website and AI Readiness Scoring
        |
Observed AI Visibility Results
        |
OpenAI Structured Analysis
        |
Supabase Database + CSV Export
        |
Streamlit Dashboard

## Project Structure

| File | Purpose |
|------|---------|
| main.py | Main lead generation pipeline |
| scraper.py | Website evidence extraction |
| scoring.py | Configurable gap scoring |
| prompts.py | AI analysis instructions |
| ai_analyzer.py | Structured OpenAI analysis |
| visibility.py | Web search and visibility testing |
| database.py | Supabase integration |
| app.py | Streamlit dashboard |
| schema.sql | Database table structure |
| leads.csv | Business input data |
| results.csv | Generated prospect results |
| visibility_results.json | Saved visibility results |
| requirements.txt | Python dependencies |
| .env.example | Environment variable template |
| discovery.py | Automated business website discovery |
| test_discovery.py | Website discovery testing |

## Installation

Clone the repository and navigate to the project folder.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a .env file using .env.example as a template.

Required environment variables:

```env
OPENAI_API_KEY=
SUPABASE_URL=
SUPABASE_KEY=
```

Create a Supabase project and execute schema.sql
using the Supabase SQL Editor.

## Running the Application

Run AI visibility tests:

```bash
python test_ai_visibility.py
```

Run the lead generation pipeline:

```bash
python main.py
```

Launch the dashboard:

```bash
streamlit run app.py
```

The main pipeline automatically saves prospect records
to Supabase and exports the results to a CSV file.

## Scoring Methodology

### Website Gap Score

A weighted score from 0 to 100 based on detected
homepage technical, accessibility, trust and
conversion indicators.

Higher scores indicate more potential improvement
opportunities.

### AI Readiness Gap Score

A weighted score from 0 to 100 based on structured
data, FAQ-style headings, local content, reviews,
meta descriptions and social media links.

This is a heuristic readiness assessment, not a
direct measurement of AI search rankings.

### Observed AI Visibility

Five unbranded local roofing queries are submitted
using OpenAI web search.

Visibility Score = Business Mentions / Successful
Queries x 100

Observed Visibility Gap = 100 - Visibility Score

Business aliases are used to improve name matching.

## Sample Results

| Business | Website Gap | AI Readiness Gap | AI Visibility | Observed Gap |
|----------|-------------|------------------|---------------|--------------|
| Loonstyn Roofing | N/A | N/A | 40% | 60 |
| Philadelphia Quality Roofing | 10 | 25 | 20% | 80 |
| Philly Roofing & Exterior Services | 0 | 25 | 0% | 100 |
| Pace Roofing | 10 | 25 | 80% | 20 |
| Top Tier Roofing | 0 | 10 | 60% | 40 |

## Error Handling

When a website cannot be accessed directly, the
application uses public web search to collect
business information and source URLs.

Website-based scores remain unavailable when
sufficient direct website evidence is missing.

Database upsert operations prevent duplicate
business records.

## Limitations

- Website checks primarily analyze homepage content.
- Missing indicators do not necessarily represent
  confirmed website defects.
- AI visibility results are based on a small sample
  of OpenAI web-search answers.
- Results may vary between executions.
- Business-name matching may produce false positives
  or miss alternative names.
- Perplexity and Google AI Overviews are not tested
  directly.
- AI-generated outreach and factual claims require
  human review before use.
- Website discovery uses AI-powered web search.
  Known reference URLs are retained for validation
  and fallback because search results may be inaccurate.

## Security

API credentials are stored in environment variables
and excluded from version control.

Supabase Row Level Security is enabled.

No API credentials are included in the repository.

## Future Improvements

- Multi-page website analysis
- Improved business entity matching
- Additional AI search platform testing
- Automated evidence validation
- Scheduled prospect refresh
- CRM integration

## Author

Ramyasri Kanugula

Momentum Digital Technical Assessment
