import streamlit as st
import pandas as pd
import json
import altair as alt
from database import get_prospects

st.set_page_config(
    page_title="ProspectIQ",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 ProspectIQ")

st.caption(
    "AI-Powered Lead Generation & Business Intelligence"
)

st.markdown(
    "Philadelphia Roofing Industry | Momentum Digital Assessment"
)


@st.cache_data(ttl=60)
def load_data():
    records = get_prospects()
    return pd.DataFrame(records)


try:
    df = load_data()

except Exception:
    st.error("Unable to connect to the prospect database.")
    st.stop()


if df.empty:
    st.warning("No prospect records available.")
    st.stop()


numeric_columns = [
    "website_gap_score",
    "ai_gap_score",
    "ai_visibility_score",
    "observed_visibility_gap"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column], errors="coerce"
    )


# Sidebar
st.sidebar.title("ProspectIQ")

st.sidebar.header("Filters")

selected_business = st.sidebar.selectbox(
    "Select Business",
    ["All Businesses"] + df["business_name"].tolist()
)

if st.sidebar.button("Refresh Data"):
    st.cache_data.clear()
    st.rerun()


# Summary metrics
st.subheader("Campaign Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Prospects",
    len(df)
)

col2.metric(
    "Websites Scraped",
    int((df["scrape_status"] == "success").sum())
)

col3.metric(
    "Average AI Visibility",
    f"{df['ai_visibility_score'].mean():.0f}%"
)

col4.metric(
    "Average Visibility Gap",
    f"{df['observed_visibility_gap'].mean():.0f}%"
)

st.divider()


# Business comparison
st.subheader("Prospect Comparison")

comparison = df[[
    "business_name",
    "website_gap_score",
    "ai_gap_score",
    "ai_visibility_score",
    "observed_visibility_gap"
]].copy()

comparison.columns = [
    "Business",
    "Website Gap",
    "AI Readiness Gap",
    "AI Visibility %",
    "Observed Visibility Gap"
]

st.dataframe(
    comparison,
    use_container_width=True,
    hide_index=True
)


st.subheader("Observed AI Visibility")

chart = alt.Chart(df).mark_bar(
    color="#2563EB"
).encode(
    x=alt.X(
        "ai_visibility_score:Q",
        title="AI Visibility (%)",
        scale=alt.Scale(domain=[0, 100])
    ),
    y=alt.Y(
        "business_name:N",
        sort="-x",
        title=None,
        axis=alt.Axis(labelLimit=350)
    ),
    tooltip=[
        "business_name",
        "ai_visibility_score"
    ]
).properties(height=280)

st.altair_chart(chart, width="stretch")

st.caption(
    "Visibility is based on sampled OpenAI web-search "
    "answers, not universal AI search rankings."
)

st.divider()


# Individual business analysis
if selected_business == "All Businesses":
    filtered_df = df
else:
    filtered_df = df[
        df["business_name"] == selected_business
    ]


def format_score(value):
    if pd.isna(value):
        return "N/A"
    return f"{value:.0f}/100"


st.subheader("Prospect Intelligence")

for index, row in filtered_df.iterrows():

    with st.expander(
        row["business_name"],
        expanded=(selected_business != "All Businesses")
    ):

        st.markdown(
            f"**Website:** {row['website_url']}"
        )

        st.write(
            "Evidence type:",
            row["evidence_type"]
        )

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Website Gap",
            format_score(row["website_gap_score"])
        )

        c2.metric(
            "AI Readiness Gap",
            format_score(row["ai_gap_score"])
        )

        c3.metric(
            "Observed Visibility Gap",
            format_score(row["observed_visibility_gap"])
        )

        tab1, tab2, tab3, tab4 = st.tabs([
            "Gap Analysis",
            "Sales Hook",
            "Outreach Email",
            "Prospect Brief"
        ])

        with tab1:

            st.markdown("**Website findings**")
            st.write(row["website_gap_reason"])

            st.markdown("**AI readiness findings**")
            st.write(row["ai_gap_reason"])

            st.markdown("**Observed AI visibility**")

            st.write(
                f"Mentioned in {row['ai_mentions']} "
                f"of {row['ai_queries_tested']} queries."
            )

            matched = json.loads(
                row["matched_queries"] or "[]"
            )

            for query in matched:
                st.write("-", query)

        with tab2:

            st.markdown("**Personalized Sales Hook**")
            st.info(row["hook"])

            source = row["hook_source"]

            if isinstance(source, str) and source.startswith(
                ("https://", "http://")
            ):
                st.link_button(
                    "View Evidence Source",
                    source
                )

        with tab3:

            st.code(
                row["outreach_email"],
                language=None
            )

        with tab4:

            st.write(row["prospect_brief"])

            st.download_button(
                "Download Prospect Brief",
                data=row["prospect_brief"],
                file_name=f"{row['business_name']}_brief.txt",
                mime="text/plain",
                key=f"brief_{index}"
            )


st.divider()

st.download_button(
    label="Download All Prospect Results",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name="ProspectIQ_results.csv",
    mime="text/csv"
)

st.caption(
    "ProspectIQ | Developed by Ramyasri Kanugula"
)
