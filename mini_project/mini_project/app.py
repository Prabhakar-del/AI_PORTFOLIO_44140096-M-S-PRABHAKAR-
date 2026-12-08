
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from groq import Groq
import json
import html

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="SOCIALIQ | Social Intelligence",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)

MODEL_NAME = "openai/gpt-oss-20b"

# --------------------------------------------------
# DESIGN SYSTEM
# --------------------------------------------------

st.markdown("""

<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --ink: #303832;
    --muted: #858C83;
    --paper: #E9E9E2;
    --white: #F0F0E9;
    --line: #D4D5CC;
    --orange: #C87950;
    --orange-soft: #E9D9CE;
    --navy: #283139;
    --sage: #DCE2D7;
    --lavender: #E2DDE7;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: var(--paper);
    color: var(--ink);
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4 {
    font-family: 'Space Grotesk', sans-serif !important;
    letter-spacing: -0.7px;
    color: var(--ink);
}

p, label, span {
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stSidebar"] {
    background: #E1E2DA;
    border-right: 1px solid #D0D2C9;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.5rem;
}

[data-testid="stSidebar"] h1 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 27px;
    font-weight: 700;
    letter-spacing: -1.5px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 10px 12px;
    border-radius: 11px;
    font-size: 13px;
    color: #525C53;
    transition: background 0.2s ease;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #D4D9CF;
}

[data-testid="stFileUploader"] {
    background: #E6E7DF;
    border: 1px dashed #B9BEB2;
    border-radius: 14px;
    padding: 12px;
}

.stButton > button {
    background: #C87950;
    color: #FFFFFF;
    border: 1px solid #C87950;
    border-radius: 10px;
    padding: 0.55rem 1.1rem;
    font-weight: 700;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background: #AD6846;
    border-color: #AD6846;
    color: #FFFFFF;
    transform: translateY(-1px);
}

.stDownloadButton > button {
    border-radius: 10px;
    background: #DDE2D8;
    color: #303832;
    border: 1px solid #C9D0C4;
}

[data-testid="stMetric"] {
    background: transparent;
}

[data-testid="stDataFrame"] {
    border: 1px solid #D4D5CC;
    border-radius: 14px;
    overflow: hidden;
}

hr {
    border-color: #D4D5CC;
}

.eyebrow {
    color: #B66D49;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.page-heading {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 32px;
    font-weight: 700;
    letter-spacing: -1.4px;
    margin: 3px 0 5px 0;
    color: #303832;
}

.page-description {
    color: #737C72;
    font-size: 13px;
    margin-bottom: 22px;
}

.bento-card {
    background: #F0F0E9;
    border: 1px solid #D8D9D0;
    border-radius: 19px;
    padding: 21px 22px;
    min-height: 135px;
    box-shadow: 0 3px 14px rgba(40, 49, 43, 0.035);
}

.bento-card-dark {
    background: #283139;
    color: #F0F0E9;
    border: 1px solid #283139;
    border-radius: 19px;
    padding: 23px 24px;
    min-height: 160px;
}

.bento-card-dark .eyebrow {
    color: #D99A76;
}

.bento-card-dark h2,
.bento-card-dark h3,
.bento-card-dark p {
    color: #F0F0E9;
}

.metric-label {
    color: #7D867C;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.1px;
    text-transform: uppercase;
}

.metric-value {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 31px;
    font-weight: 700;
    letter-spacing: -1.4px;
    color: #303832;
    margin-top: 10px;
}

.metric-note {
    color: #81897F;
    font-size: 11px;
    margin-top: 5px;
}

.hero-number {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(36px, 5vw, 58px);
    font-weight: 700;
    letter-spacing: -3px;
    line-height: 1.05;
    margin: 15px 0 8px 0;
}

.hero-caption {
    color: #C8CEC9 !important;
    font-size: 12px;
}

.section-label {
    color: #7D867C;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.7px;
    text-transform: uppercase;
    margin: 12px 0 10px 0;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #F0F0E9;
    border: 1px solid #D8D9D0;
    border-radius: 17px;
}

[data-testid="stAlert"] {
    background: #E1E5DC;
    border: 1px solid #CFD7CB;
    color: #465347;
    border-radius: 12px;
}

@media (max-width: 768px) {
    .block-container {
        padding: 1rem 1rem 2rem 1rem;
    }

    .page-heading {
        font-size: 26px;
    }

    .metric-value {
        font-size: 25px;
    }
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# REUSABLE DESIGN FUNCTIONS
# --------------------------------------------------

def page_header(eyebrow, title, description):
    st.markdown(
        f"""
        <div class="eyebrow">{eyebrow}</div>
        <div class="page-heading">{title}</div>
        <div class="page-description">{description}</div>
        """,
        unsafe_allow_html=True
    )


def metric_card(label, value, note=""):
    st.markdown(
        f"""
        <div class="bento-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def dark_feature_card(label, value, description):
    st.markdown(
        f"""
        <div class="bento-card-dark">
            <div class="eyebrow">{label}</div>
            <div class="hero-number">{value}</div>
            <p class="hero-caption">{description}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def chart_layout(fig, height=320):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="DM Sans",
            color="#777970",
            size=11
        ),
        margin=dict(l=10, r=10, t=25, b=10),
        hoverlabel=dict(
            bgcolor="#202A36",
            font_color="white",
            bordercolor="#202A36"
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0
        )
    )

    fig.update_xaxes(
        showgrid=False,
        linecolor="#E8E6DE",
        zeroline=False
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor="#EEEDE7",
        zeroline=False
    )

    return fig


# --------------------------------------------------
# SIDEBAR AND NAVIGATION
# --------------------------------------------------

with st.sidebar:
    st.markdown("# SOCIALIQ")
    st.markdown(
        '<div class="eyebrow">SOCIAL INTELLIGENCE PLATFORM</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("**WORKSPACE**")

    selected_page = st.radio(
        "Navigation",
        [
            "Intelligence Overview",
            "Performance Analytics",
            "Platform Intelligence",
            "Content Explorer",
            "AI Strategy Studio",
            "Publishing Intelligence",
            "Dataset Management"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("**DATA SOURCE**")

    uploaded_file = st.file_uploader(
        "Upload social_posts.csv",
        type=["csv"]
    )

    st.caption("Upload your social media dataset to activate intelligence.")

    st.divider()

    st.markdown(
        '<div class="eyebrow">SOCIALIQ / 2026</div>',
        unsafe_allow_html=True
    )
    st.caption("Your data. Your intelligence. Your strategy.")


# --------------------------------------------------
# DATASET VALIDATION
# --------------------------------------------------

required_columns = [
    "post_id",
    "platform",
    "post_type",
    "posted_at",
    "caption",
    "likes",
    "comments",
    "shares"
]

if uploaded_file is None:
    page_header(
        "SOCIAL INTELLIGENCE PLATFORM",
        "Welcome to SOCIALIQ.",
        "Your social media intelligence workspace is ready."
    )

    st.markdown(
        """
        <div class="bento-card-dark">
            <div class="eyebrow">GET STARTED</div>
            <h2 style="font-size:34px; margin-top:16px;">
                Turn social data into smarter decisions.
            </h2>
            <p style="color:#C4C9CC; max-width:550px;">
                Upload your social media CSV dataset using the sidebar.
                SOCIALIQ will calculate engagement, discover publishing
                patterns and unlock AI-powered content intelligence.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.info("Upload your CSV file in the left sidebar to begin.")

    st.stop()


try:
    df = pd.read_csv(uploaded_file)

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        st.error(
            "Missing required columns: "
            + ", ".join(missing_columns)
        )
        st.stop()

    if df.empty:
        st.error("The uploaded CSV file is empty.")
        st.stop()

except Exception as e:
    st.error(f"Unable to read the uploaded CSV file: {e}")
    st.stop()


# --------------------------------------------------
# DATA PREPARATION
# --------------------------------------------------

df = df.copy()

for column in ["likes", "comments", "shares"]:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    ).fillna(0)

df["engagement_score"] = (
    df["likes"] + df["comments"] + df["shares"]
)

df["posted_at"] = pd.to_datetime(
    df["posted_at"],
    errors="coerce"
)

time_df = df.dropna(subset=["posted_at"]).copy()

if not time_df.empty:
    time_df["posting_day"] = time_df["posted_at"].dt.day_name()
    time_df["posting_hour"] = time_df["posted_at"].dt.hour

filtered_df = df.copy()

# Platform filter
platform_options = ["All Platforms"] + sorted(
    df["platform"].dropna().astype(str).unique().tolist()
)

with st.sidebar:
    selected_platform = st.selectbox(
        "Filter platform",
        platform_options
    )

if selected_platform != "All Platforms":
    filtered_df = filtered_df[
        filtered_df["platform"] == selected_platform
    ].copy()

filtered_time_df = filtered_df.dropna(
    subset=["posted_at"]
).copy()

if not filtered_time_df.empty:
    filtered_time_df["posting_day"] = (
        filtered_time_df["posted_at"].dt.day_name()
    )
    filtered_time_df["posting_hour"] = (
        filtered_time_df["posted_at"].dt.hour
    )

total_posts = len(filtered_df)
total_engagement = filtered_df["engagement_score"].sum()

average_engagement = (
    filtered_df["engagement_score"].mean()
    if total_posts > 0 else 0
)

total_likes = filtered_df["likes"].sum()
total_comments = filtered_df["comments"].sum()
total_shares = filtered_df["shares"].sum()

top_10_posts = filtered_df.sort_values(
    "engagement_score",
    ascending=False
).head(10)

caption_data = top_10_posts[
    ["post_type", "caption", "engagement_score"]
].fillna("").to_dict(orient="records")

best_day = "Not available"
best_hour = "Not available"
best_posting_slot = "Not available"

if not filtered_time_df.empty:
    day_order = [
        "Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"
    ]

    day_engagement = filtered_time_df.groupby(
        "posting_day"
    )["engagement_score"].mean()

    hour_engagement = filtered_time_df.groupby(
        "posting_hour"
    )["engagement_score"].mean()

    if not day_engagement.empty and not hour_engagement.empty:
        best_day = day_engagement.idxmax()
        best_hour = hour_engagement.idxmax()
        best_posting_slot = f"{best_day} at {best_hour}:00"


# --------------------------------------------------
# PLOTLY CHART CONFIGURATION
# --------------------------------------------------

chart_colors = [
    "#E87942",
    "#283747",
    "#9BAE9A",
    "#B8A6C9",
    "#D7B98E",
    "#8D9AA5"
]


# --------------------------------------------------
# PAGE 1: INTELLIGENCE OVERVIEW
# --------------------------------------------------

if selected_page == "Intelligence Overview":

    page_header(
        "SOCIALIQ / COMMAND CENTRE",
        "Intelligence Overview",
        "A complete view of your social media performance."
    )

    # Asymmetric hero composition
    hero_col, side_col = st.columns([1.55, 1])

    with hero_col:
        dark_feature_card(
            "TOTAL ENGAGEMENT",
            f"{int(total_engagement):,}",
            "Combined likes, comments and shares across your selected dataset."
        )

    with side_col:
        metric_card(
            "TOTAL POSTS",
            f"{total_posts:,}",
            "Posts in current selection"
        )

        st.write("")

        metric_card(
            "AVERAGE ENGAGEMENT",
            f"{average_engagement:,.2f}",
            "Average interactions per post"
        )

    st.write("")

    # Three different metric modules
    col1, col2, col3 = st.columns([1, 1, 1])

    with col1:
        metric_card(
            "TOTAL LIKES",
            f"{int(total_likes):,}",
            "Audience reactions"
        )

    with col2:
        metric_card(
            "COMMENTS",
            f"{int(total_comments):,}",
            "Audience conversations"
        )

    with col3:
        metric_card(
            "SHARES",
            f"{int(total_shares):,}",
            "Content distribution"
        )

    st.write("")

    # Main analytical canvas
    chart_col, insight_col = st.columns([1.55, 1])

    with chart_col:
        with st.container(border=True):
            st.markdown(
                '<div class="section-label">PERFORMANCE TRAJECTORY</div>',
                unsafe_allow_html=True
            )

            if not filtered_time_df.empty:
                trend_df = filtered_time_df.copy()
                trend_df["date"] = trend_df["posted_at"].dt.date

                trend = trend_df.groupby(
                    "date"
                )["engagement_score"].sum().reset_index()

                fig = px.area(
                    trend,
                    x="date",
                    y="engagement_score",
                    markers=True
                )

                fig.update_traces(
                    line_color="#E87942",
                    fillcolor="rgba(232,121,66,0.13)",
                    marker=dict(size=6)
                )

                fig = chart_layout(fig, 310)
                fig.update_layout(
                    xaxis_title="Posting date",
                    yaxis_title="Total engagement"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )
            else:
                st.info("No valid posting dates are available.")

    with insight_col:
        with st.container(border=True):
            st.markdown(
                '<div class="section-label">PUBLISHING INTELLIGENCE</div>',
                unsafe_allow_html=True
            )

            st.markdown("### Best posting window")

            st.markdown(
                f"""
                <div style="background:#202A36; border-radius:15px;
                padding:20px; color:white;">
                    <div style="color:#F0A078; font-size:10px;
                    letter-spacing:1.5px; font-weight:700;">
                        CALCULATED BEST SLOT
                    </div>
                    <div style="font-family:Space Grotesk;
                    font-size:27px; font-weight:700;
                    margin-top:12px;">
                        {html.escape(str(best_posting_slot))}
                    </div>
                    <div style="font-size:11px; color:#C4C9CC;
                    margin-top:8px;">
                        Based on average engagement in your dataset
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.write("")

            st.metric("Best performing day", best_day)
            st.metric(
                "Best performing hour",
                f"{best_hour}:00" if best_hour != "Not available"
                else "Not available"
            )

    st.write("")

    # Lower bento modules
    left_col, right_col = st.columns([1, 1])

    with left_col:
        with st.container(border=True):
            st.markdown(
                '<div class="section-label">CONTENT FORMAT PERFORMANCE</div>',
                unsafe_allow_html=True
            )

            format_data = filtered_df.groupby(
                "post_type"
            )["engagement_score"].mean().reset_index()

            if not format_data.empty:
                fig = px.bar(
                    format_data,
                    x="post_type",
                    y="engagement_score",
                    color="post_type",
                    color_discrete_sequence=chart_colors
                )

                fig.update_layout(showlegend=False)
                fig = chart_layout(fig, 280)

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

    with right_col:
        with st.container(border=True):
            st.markdown(
                '<div class="section-label">PLATFORM DISTRIBUTION</div>',
                unsafe_allow_html=True
            )

            platform_data = filtered_df.groupby(
                "platform"
            ).size().reset_index(name="posts")

            if not platform_data.empty:
                fig = px.pie(
                    platform_data,
                    names="platform",
                    values="posts",
                    hole=0.68,
                    color_discrete_sequence=chart_colors
                )

                fig.update_traces(
                    textposition="inside",
                    textinfo="percent"
                )

                fig = chart_layout(fig, 280)

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )


# --------------------------------------------------
# PAGE 2: PERFORMANCE ANALYTICS
# --------------------------------------------------

elif selected_page == "Performance Analytics":

    page_header(
        "ANALYTICS / DEEP DIVE",
        "Performance Analytics",
        "Explore engagement patterns and identify what performs best."
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        metric_card(
            "ENGAGEMENT",
            f"{int(total_engagement):,}",
            "Total interactions"
        )

    with c2:
        metric_card(
            "AVERAGE",
            f"{average_engagement:.2f}",
            "Interactions per post"
        )

    with c3:
        metric_card(
            "TOP POSTS",
            str(min(10, total_posts)),
            "Highest engagement posts"
        )

    st.write("")

    chart_left, chart_right = st.columns(2)

    with chart_left:
        with st.container(border=True):
            st.markdown("### Engagement by post type")

            type_data = filtered_df.groupby(
                "post_type"
            )["engagement_score"].mean().reset_index()

            fig = px.bar(
                type_data,
                x="post_type",
                y="engagement_score",
                color="post_type",
                color_discrete_sequence=chart_colors
            )

            fig.update_layout(showlegend=False)
            fig = chart_layout(fig, 330)

            st.plotly_chart(fig, use_container_width=True)

    with chart_right:
        with st.container(border=True):
            st.markdown("### Engagement by posting day")

            if not filtered_time_df.empty:
                day_order = [
                    "Monday", "Tuesday", "Wednesday",
                    "Thursday", "Friday", "Saturday", "Sunday"
                ]

                day_data = filtered_time_df.groupby(
                    "posting_day"
                )["engagement_score"].mean().reindex(
                    day_order
                ).dropna().reset_index()

                fig = px.bar(
                    day_data,
                    x="posting_day",
                    y="engagement_score",
                    color_discrete_sequence=["#E87942"]
                )

                fig = chart_layout(fig, 330)

                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No valid posting dates found.")

    with st.container(border=True):
        st.markdown("### Engagement by posting hour")

        if not filtered_time_df.empty:
            hour_data = filtered_time_df.groupby(
                "posting_hour"
            )["engagement_score"].mean().reset_index()

            fig = px.line(
                hour_data,
                x="posting_hour",
                y="engagement_score",
                markers=True
            )

            fig.update_traces(
                line_color="#E87942",
                marker_size=8
            )

            fig = chart_layout(fig, 350)

            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No valid posting times found.")

    with st.container(border=True):
        st.markdown("### Top 10 performing posts")

        st.dataframe(
            top_10_posts[
                ["post_id", "platform", "post_type",
                 "caption", "engagement_score"]
            ],
            use_container_width=True,
            hide_index=True
        )


# --------------------------------------------------
# PAGE 3: PLATFORM INTELLIGENCE
# --------------------------------------------------

elif selected_page == "Platform Intelligence":

    page_header(
        "CHANNELS / COMPARISON",
        "Platform Intelligence",
        "Compare the performance of your social media channels."
    )

    platform_summary = filtered_df.groupby(
        "platform"
    ).agg(
        total_posts=("post_id", "count"),
        total_engagement=("engagement_score", "sum"),
        average_engagement=("engagement_score", "mean"),
        likes=("likes", "sum"),
        comments=("comments", "sum"),
        shares=("shares", "sum")
    ).reset_index()

    if not platform_summary.empty:

        best_platform = platform_summary.sort_values(
            "average_engagement",
            ascending=False
        ).iloc[0]

        a, b = st.columns([1.3, 1])

        with a:
            dark_feature_card(
                "LEADING PLATFORM",
                html.escape(str(best_platform["platform"])),
                f"Highest average engagement: "
                f"{best_platform['average_engagement']:.2f}"
            )

        with b:
            metric_card(
                "PLATFORMS ANALYSED",
                str(len(platform_summary)),
                "Channels in current selection"
            )

        st.write("")

        with st.container(border=True):
            st.markdown("### Average engagement by platform")

            fig = px.bar(
                platform_summary,
                x="platform",
                y="average_engagement",
                color="platform",
                color_discrete_sequence=chart_colors,
                text_auto=".2f"
            )

            fig.update_layout(showlegend=False)
            fig = chart_layout(fig, 350)

            st.plotly_chart(fig, use_container_width=True)

        with st.container(border=True):
            st.markdown("### Platform performance breakdown")

            st.dataframe(
                platform_summary.round(2),
                use_container_width=True,
                hide_index=True
            )

    else:
        st.info("No platform data available.")


# --------------------------------------------------
# PAGE 4: CONTENT EXPLORER
# --------------------------------------------------

elif selected_page == "Content Explorer":

    page_header(
        "CONTENT / DISCOVERY",
        "Content Explorer",
        "Explore, filter and rank your social media posts."
    )

    filter_col1, filter_col2 = st.columns(2)

    with filter_col1:
        post_types = ["All Types"] + sorted(
            filtered_df["post_type"].dropna().astype(str).unique().tolist()
        )

        selected_type = st.selectbox(
            "Filter by post type",
            post_types
        )

    with filter_col2:
        sort_option = st.selectbox(
            "Sort posts",
            ["Highest engagement", "Lowest engagement", "Latest posts"]
        )

    explorer_df = filtered_df.copy()

    if selected_type != "All Types":
        explorer_df = explorer_df[
            explorer_df["post_type"] == selected_type
        ]

    if sort_option == "Highest engagement":
        explorer_df = explorer_df.sort_values(
            "engagement_score",
            ascending=False
        )
    elif sort_option == "Lowest engagement":
        explorer_df = explorer_df.sort_values(
            "engagement_score",
            ascending=True
        )
    else:
        explorer_df = explorer_df.sort_values(
            "posted_at",
            ascending=False
        )

    st.caption(f"{len(explorer_df)} posts found")

    for index, (_, post) in enumerate(explorer_df.iterrows(), start=1):

        with st.container(border=True):
            left, right = st.columns([1.6, 1])

            with left:
                st.markdown(
                    f"**POST {index:03d} · "
                    f"{html.escape(str(post['platform']))}**"
                )

                st.markdown(
                    f"### {html.escape(str(post['post_type']))}"
                )

                caption = str(post["caption"])
                st.write(caption if caption.strip() else "No caption available.")

            with right:
                st.metric(
                    "Engagement score",
                    int(post["engagement_score"])
                )

                st.caption(
                    f"Likes: {int(post['likes'])} · "
                    f"Comments: {int(post['comments'])} · "
                    f"Shares: {int(post['shares'])}"
                )

                st.caption(
                    f"Posted: {post['posted_at']}"
                    if pd.notna(post["posted_at"])
                    else "Posting date unavailable"
                )


# --------------------------------------------------
# PAGE 5: AI STRATEGY STUDIO
# --------------------------------------------------

elif selected_page == "AI Strategy Studio":

    page_header(
        "AI / CREATIVE INTELLIGENCE",
        "AI Strategy Studio",
        "Understand your strongest captions and generate new content ideas."
    )

    api_key = st.secrets.get("GROQ_API_KEY", "")

    if not api_key:
        st.error(
            "Groq API key not found. Add GROQ_API_KEY to "
            ".streamlit/secrets.toml."
        )
        st.stop()

    client = Groq(api_key=api_key)

    ai_left, ai_right = st.columns([1.35, 1])

    with ai_left:
        dark_feature_card(
            "AI CONTENT INTELLIGENCE",
            "Create smarter.",
            "Discover caption patterns and turn successful content into new ideas."
        )

    with ai_right:
        metric_card(
            "REFERENCE POSTS",
            str(len(caption_data)),
            "Top-performing posts analysed"
        )

        st.write("")

        metric_card(
            "AI CONTENT IDEAS",
            "05",
            "Ideas generated per request"
        )

    st.write("")

    with st.container(border=True):
        st.markdown("### Caption intelligence")

        st.write(
            "SOCIALIQ uses your top-performing posts as reference material "
            "to identify caption patterns."
        )

        st.dataframe(
            top_10_posts[
                ["post_type", "caption", "engagement_score"]
            ],
            use_container_width=True,
            hide_index=True
        )

        if st.button(
            "Analyse captions with AI",
            key="analyze_captions"
        ):

            if not caption_data:
                st.warning("No posts are available for analysis.")

            else:
                with st.spinner("Analysing your top captions..."):

                    try:
                        analysis_prompt = f"""
                        Analyse these top-performing social media posts:

                        {json.dumps(caption_data, ensure_ascii=False)}

                        Explain in simple language:

                        1. Common caption length patterns.
                        2. Hashtag usage patterns.
                        3. Whether captions use questions.
                        4. What writing style appears effective.
                        5. Suggestions to improve future captions.

                        Do not invent numerical analytics.
                        Keep the analysis clear and practical.
                        """

                        response = client.chat.completions.create(
                            model=MODEL_NAME,
                            messages=[
                                {
                                    "role": "user",
                                    "content": analysis_prompt
                                }
                            ],
                            temperature=0.5
                        )

                        st.success("Caption analysis completed.")

                        st.markdown(
                            response.choices[0].message.content
                        )

                    except Exception as e:
                        st.error(f"AI analysis failed: {e}")

    st.write("")

    with st.container(border=True):
        st.markdown("### AI content idea generator")

        st.markdown(
            f"**Calculated posting slot:** "
            f"`{best_posting_slot}`"
        )

        if st.button(
            "Generate 5 content ideas",
            key="generate_ideas"
        ):

            if best_posting_slot == "Not available":
                st.warning(
                    "A valid posting time is required before generating ideas."
                )

            elif not caption_data:
                st.warning("No posts are available to generate ideas.")

            else:
                with st.spinner(
                    "Your AI content strategist is creating ideas..."
                ):

                    try:
                        idea_prompt = f"""
                        You are a professional social media strategist.

                        Study these top-performing posts:

                        {json.dumps(caption_data, ensure_ascii=False)}

                        Generate exactly 5 original content ideas.

                        Every idea MUST use this exact best_time:
                        {best_posting_slot}

                        Return ONLY valid JSON in this format:

                        {{
                            "ideas": [
                                {{
                                    "platform": "Instagram",
                                    "post_type": "Image",
                                    "caption": "Your caption here",
                                    "best_time": "{best_posting_slot}"
                                }}
                            ]
                        }}

                        Generate exactly 5 ideas.
                        Do not add explanations outside the JSON.
                        """

                        idea_response = client.chat.completions.create(
                            model=MODEL_NAME,
                            messages=[
                                {
                                    "role": "user",
                                    "content": idea_prompt
                                }
                            ],
                            temperature=0.7
                        )

                        ai_text = (
                            idea_response.choices[0]
                            .message.content.strip()
                        )

                        if ai_text.startswith("```"):
                            ai_text = ai_text.replace(
                                "```json", ""
                            ).replace("```", "").strip()

                        ideas_data = json.loads(ai_text)
                        ideas = ideas_data.get("ideas", [])

                        required_idea_fields = [
                            "platform",
                            "post_type",
                            "caption",
                            "best_time"
                        ]

                        if len(ideas) != 5:
                            st.error(
                                "AI did not generate exactly five ideas."
                            )

                        elif not all(
                            isinstance(idea, dict)
                            and all(
                                field in idea
                                for field in required_idea_fields
                            )
                            for idea in ideas
                        ):
                            st.error(
                                "AI returned incomplete content ideas."
                            )

                        elif not all(
                            idea["best_time"] == best_posting_slot
                            for idea in ideas
                        ):
                            st.error(
                                "AI returned an incorrect posting time. "
                                "Please generate the ideas again."
                            )

                        else:
                            st.success(
                                "Five content ideas generated successfully!"
                            )

                            for index, idea in enumerate(ideas, start=1):

                                with st.container(border=True):
                                    st.markdown(
                                        f"### IDEA {index:02d}"
                                    )

                                    st.caption(
                                        f"{idea['platform']} · "
                                        f"{idea['post_type']}"
                                    )

                                    st.write(idea["caption"])

                                    st.code(
                                        idea["caption"],
                                        language="text"
                                    )

                                    st.caption(
                                        f"Recommended time: "
                                        f"{idea['best_time']}"
                                    )

                    except json.JSONDecodeError:
                        st.error(
                            "The AI response was not valid JSON. "
                            "Please try again."
                        )

                    except Exception as e:
                        st.error(
                            f"Content idea generation failed: {e}"
                        )


# --------------------------------------------------
# PAGE 6: PUBLISHING INTELLIGENCE
# --------------------------------------------------

elif selected_page == "Publishing Intelligence":

    page_header(
        "PUBLISHING / TIMING",
        "Publishing Intelligence",
        "Discover when your audience responds best."
    )

    a, b = st.columns([1.3, 1])

    with a:
        dark_feature_card(
            "BEST CALCULATED POSTING SLOT",
            html.escape(str(best_posting_slot)),
            "Based on average engagement from valid posting timestamps."
        )

    with b:
        metric_card(
            "VALID TIMESTAMPS",
            f"{len(filtered_time_df):,}",
            "Posts included in timing analysis"
        )

    st.write("")

    if not filtered_time_df.empty:

        day_order = [
            "Monday", "Tuesday", "Wednesday",
            "Thursday", "Friday", "Saturday", "Sunday"
        ]

        heatmap_data = filtered_time_df.pivot_table(
            index="posting_day",
            columns="posting_hour",
            values="engagement_score",
            aggfunc="mean"
        )

        heatmap_data = heatmap_data.reindex(day_order)

        with st.container(border=True):
            st.markdown("### Posting day and hour heatmap")

            fig = go.Figure(
                data=go.Heatmap(
                    z=heatmap_data.values,
                    x=heatmap_data.columns,
                    y=heatmap_data.index,
                    colorscale=[
                        [0, "#F3E9DF"],
                        [0.5, "#E9A47D"],
                        [1, "#C75E32"]
                    ],
                    colorbar=dict(title="Avg. engagement"),
                    hovertemplate=(
                        "Day: %{y}<br>"
                        "Hour: %{x}:00<br>"
                        "Average engagement: %{z:.2f}"
                        "<extra></extra>"
                    )
                )
            )

            fig.update_layout(
                height=390,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(
                    family="DM Sans",
                    color="#777970"
                ),
                margin=dict(l=10, r=10, t=20, b=10),
                xaxis_title="Posting hour",
                yaxis_title="Posting day"
            )

            st.plotly_chart(fig, use_container_width=True)

        left, right = st.columns(2)

        with left:
            with st.container(border=True):
                st.markdown("### Average engagement by day")

                day_data = filtered_time_df.groupby(
                    "posting_day"
                )["engagement_score"].mean().reindex(
                    day_order
                ).dropna().reset_index()

                fig = px.bar(
                    day_data,
                    x="posting_day",
                    y="engagement_score",
                    color_discrete_sequence=["#E87942"]
                )

                fig = chart_layout(fig, 300)
                st.plotly_chart(fig, use_container_width=True)

        with right:
            with st.container(border=True):
                st.markdown("### Average engagement by hour")

                hour_data = filtered_time_df.groupby(
                    "posting_hour"
                )["engagement_score"].mean().reset_index()

                fig = px.line(
                    hour_data,
                    x="posting_hour",
                    y="engagement_score",
                    markers=True
                )

                fig.update_traces(line_color="#283747")
                fig = chart_layout(fig, 300)

                st.plotly_chart(fig, use_container_width=True)

    else:
        st.warning(
            "No valid posting timestamps are available for timing analysis."
        )


# --------------------------------------------------
# PAGE 7: DATASET MANAGEMENT
# --------------------------------------------------

elif selected_page == "Dataset Management":

    page_header(
        "DATA / MANAGEMENT",
        "Dataset Management",
        "Review your uploaded data and inspect its structure."
    )

    a, b, c = st.columns(3)

    with a:
        metric_card(
            "TOTAL RECORDS",
            f"{len(df):,}",
            "Rows in uploaded dataset"
        )

    with b:
        metric_card(
            "TOTAL COLUMNS",
            str(len(df.columns)),
            "Available data fields"
        )

    with c:
        metric_card(
            "MISSING VALUES",
            f"{int(df.isna().sum().sum()):,}",
            "Empty cells across dataset"
        )

    st.write("")

    with st.container(border=True):
        st.markdown("### Dataset preview")

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

    left, right = st.columns(2)

    with left:
        with st.container(border=True):
            st.markdown("### Column information")

            column_info = pd.DataFrame({
                "Column": df.columns,
                "Data type": df.dtypes.astype(str).values,
                "Missing values": df.isna().sum().values
            })

            st.dataframe(
                column_info,
                use_container_width=True,
                hide_index=True
            )

    with right:
        with st.container(border=True):
            st.markdown("### Dataset export")

            csv_data = filtered_df.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                "Download filtered dataset",
                data=csv_data,
                file_name="socialiq_filtered_data.csv",
                mime="text/csv"
            )

            st.caption(
                "Download the currently filtered dataset as a CSV file."
            )
