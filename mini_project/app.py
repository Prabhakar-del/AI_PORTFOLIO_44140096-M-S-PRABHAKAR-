import streamlit as st
import pandas as pd
from groq import Groq
import json

# Connect to Groq securely
client = Groq(
    api_key=st.secrets["GROQ_API_KEY"]
)
# Groq AI model
MODEL_NAME = "openai/gpt-oss-20b"

st.set_page_config(
    page_title="Social Media Post Performance Analyzer",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Social Media Post Performance Analyzer")

st.write(
    "Analyze your social media posts, discover engagement patterns "
    "and generate new content ideas using AI."
)

st.divider()

st.subheader("📁 Upload Your Social Media Dataset")

uploaded_file = st.file_uploader(
    "Choose your social_posts.csv file",
    type=["csv"]
)

if uploaded_file is not None:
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

    try:
        df = pd.read_csv(uploaded_file)

        missing_columns = [
            column for column in required_columns
            if column not in df.columns
        ]

        if missing_columns:
            st.error(
                f"Missing required columns: {', '.join(missing_columns)}"
            )

        elif df.empty:
            st.error("The uploaded CSV file is empty.")

        else:
            st.success("CSV file uploaded successfully!")

            # Platform Filter
            st.divider()
            st.subheader("🔎 Filter by Social Media Platform")

            platform_options = ["All Platforms"] + sorted(
                df["platform"].dropna().unique().tolist()
            )

            selected_platform = st.selectbox(
                "Choose a platform",
                platform_options
            )

            if selected_platform == "All Platforms":
                filtered_df = df.copy()
            else:
                filtered_df = df[
                    df["platform"] == selected_platform
                ].copy()

            st.success(
                f"Showing {len(filtered_df)} posts for {selected_platform}"
            )

            # Dataset Preview
            st.divider()
            st.subheader("📊 Dataset Preview")

            st.dataframe(filtered_df, use_container_width=True)

            # Calculate Engagement Score
            st.divider()
            st.subheader("📈 Engagement Analysis")

            filtered_df["likes"] = pd.to_numeric(
                filtered_df["likes"], errors="coerce"
            ).fillna(0)

            filtered_df["comments"] = pd.to_numeric(
                filtered_df["comments"], errors="coerce"
            ).fillna(0)

            filtered_df["shares"] = pd.to_numeric(
                filtered_df["shares"], errors="coerce"
            ).fillna(0)

            filtered_df["engagement_score"] = (
                filtered_df["likes"]
                + filtered_df["comments"]
                + filtered_df["shares"]
            )

            total_engagement = filtered_df["engagement_score"].sum()

            average_engagement = (
                filtered_df["engagement_score"].mean()
                if not filtered_df.empty else 0
            )

            col1, col2, col3 = st.columns(3)

            col1.metric("Total Posts", len(filtered_df))
            col2.metric("Total Engagement", int(total_engagement))
            col3.metric("Average Engagement", round(average_engagement, 2))

            # Best Posting Day and Hour
            st.divider()
            st.subheader("🏆 Best Posting Time")

            filtered_df["posted_at"] = pd.to_datetime(
                filtered_df["posted_at"], errors="coerce"
            )

            time_df = filtered_df.dropna(subset=["posted_at"]).copy()

            if not time_df.empty:
                time_df["posting_day"] = time_df["posted_at"].dt.day_name()
                time_df["posting_hour"] = time_df["posted_at"].dt.hour

                day_engagement = time_df.groupby(
                    "posting_day"
                )["engagement_score"].mean()

                hour_engagement = time_df.groupby(
                    "posting_hour"
                )["engagement_score"].mean()

                if not day_engagement.empty and not hour_engagement.empty:
                    best_day = day_engagement.idxmax()
                    best_hour = hour_engagement.idxmax()

                    best_posting_slot = f"{best_day} at {best_hour}:00"

                    st.success(f"Your best posting day is **{best_day}**")
                    st.success(f"Your best posting hour is **{best_hour}:00**")
                    st.info(f"Your best posting slot is **{best_posting_slot}**")
                else:
                    best_posting_slot = "Not available"
                    st.warning("Not enough data to calculate the best posting time.")
            else:
                best_posting_slot = "Not available"
                st.warning("No valid posting dates are available.")

            # Engagement by Post Type
            st.divider()
            st.subheader("Engagement by Post Type")

            type_engagement = filtered_df.groupby(
                "post_type"
            )["engagement_score"].mean()

            st.bar_chart(type_engagement)

            # Engagement by Posting Day
            st.divider()
            st.subheader("Engagement by Posting Day")

            if not time_df.empty:
                day_chart = time_df.groupby(
                    "posting_day"
                )["engagement_score"].mean()

                st.bar_chart(day_chart)
            else:
                st.warning("Posting-day chart is unavailable.")

            # Engagement by Posting Hour
            st.divider()
            st.subheader("Engagement by Posting Hour")

            if not time_df.empty:
                hour_chart = time_df.groupby(
                    "posting_hour"
                )["engagement_score"].mean()

                st.bar_chart(hour_chart)
            else:
                st.warning("Posting-hour chart is unavailable.")

            # AI Caption Analysis
            st.divider()
            st.subheader("🤖 AI Caption Analysis")

            if not filtered_df.empty:
                top_10_posts = filtered_df.sort_values(
                    by="engagement_score",
                    ascending=False
                ).head(10)

                st.write("Top 10 performing posts:")
                st.dataframe(
                    top_10_posts[
                        ["post_type", "caption", "engagement_score"]
                    ],
                    use_container_width=True
                )

                caption_data = top_10_posts[
                    ["post_type", "caption", "engagement_score"]
                ].to_dict(orient="records")

                if st.button("Analyze Captions with AI"):
                    with st.spinner("AI is analyzing your captions..."):
                        try:
                            analysis_prompt = f"""
                            Analyze these top-performing social media posts:

                            {json.dumps(caption_data, ensure_ascii=False)}

                            Explain in simple language:
                            1. Common caption length patterns.
                            2. Hashtag usage patterns.
                            3. Whether captions use questions.
                            4. What writing style appears effective.
                            5. Suggestions to improve future captions.

                            Keep the analysis clear and practical.
                            """

                            analysis_response = client.chat.completions.create(
                                model=MODEL_NAME,
                                messages=[
                                    {
                                        "role": "user",
                                        "content": analysis_prompt
                                    }
                                ],
                                temperature=0.7
                            )

                            st.markdown(
                                analysis_response.choices[0].message.content
                            )

                        except Exception as e:
                            st.error(f"AI analysis failed: {e}")
            else:
                st.warning("No posts are available for AI caption analysis.")

            # AI Content Idea Generator
            st.divider()
            st.subheader("💡 AI Content Idea Generator")

            if st.button("Generate 5 Content Ideas"):
                if best_posting_slot == "Not available":
                    st.warning(
                        "A valid best posting time is required before generating ideas."
                    )
                elif filtered_df.empty:
                    st.warning("No posts are available to generate ideas.")
                else:
                    with st.spinner("Generating 5 content ideas..."):
                        try:
                            idea_prompt = f"""
                            You are a professional social media content strategist.

                            Study these top-performing posts and generate exactly
                            5 new social media content ideas in a similar writing style.

                            Top-performing posts:
                            {json.dumps(caption_data, ensure_ascii=False)}

                            The calculated best posting slot is:
                            {best_posting_slot}

                            Every idea MUST use this exact best_time:
                            {best_posting_slot}

                            Return ONLY valid JSON in this exact format:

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

                            ai_text = idea_response.choices[0].message.content.strip()

                            if ai_text.startswith("```"):
                                ai_text = ai_text.replace("```json", "")
                                ai_text = ai_text.replace("```", "").strip()

                            ideas_data = json.loads(ai_text)
                            ideas = ideas_data.get("ideas", [])

                            if len(ideas) != 5:
                                st.error("AI did not generate exactly 5 ideas.")

                            elif not all(
                                all(
                                    key in idea
                                    for key in [
                                        "platform",
                                        "post_type",
                                        "caption",
                                        "best_time"
                                    ]
                                )
                                for idea in ideas
                            ):
                                st.error("AI returned incomplete content ideas.")

                            elif not all(
                                idea["best_time"] == best_posting_slot
                                for idea in ideas
                            ):
                                st.error(
                                    "AI returned an incorrect posting time. "
                                    "Please generate the ideas again."
                                )

                            else:
                                st.success("5 content ideas generated successfully!")

                                for index, idea in enumerate(ideas, start=1):
                                    st.markdown(f"### Idea {index}")
                                    st.write(
                                        f"**Platform:** {idea['platform']}"
                                    )
                                    st.write(
                                        f"**Post Type:** {idea['post_type']}"
                                    )
                                    st.write("**Caption:**")
                                    st.code(idea["caption"])
                                    st.write(
                                        f"**Best Time:** {idea['best_time']}"
                                    )
                                    st.divider()

                        except json.JSONDecodeError:
                            st.error(
                                "The AI response was not valid JSON. "
                                "Please try again."
                            )

                        except Exception as e:
                            st.error(f"Content idea generation failed: {e}")

    except Exception as e:
        st.error(f"An error occurred while processing the CSV file: {e}")