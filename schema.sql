CREATE TABLE IF NOT EXISTS public.prospects (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    business_name TEXT UNIQUE NOT NULL,
    website_url TEXT,
    scrape_status TEXT,
    evidence_type TEXT,
    website_gap_score NUMERIC,
    ai_gap_score NUMERIC,
    ai_mentions INTEGER,
    ai_queries_tested INTEGER,
    ai_visibility_score NUMERIC,
    observed_visibility_gap NUMERIC,
    matched_queries TEXT,
    website_gap_reason TEXT,
    ai_gap_reason TEXT,
    hook TEXT,
    hook_source TEXT,
    outreach_email TEXT,
    prospect_brief TEXT,
    error TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

ALTER TABLE public.prospects
ENABLE ROW LEVEL SECURITY;

GRANT SELECT, INSERT, UPDATE
ON public.prospects TO service_role;