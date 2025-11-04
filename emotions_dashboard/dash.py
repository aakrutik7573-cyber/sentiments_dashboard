import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# -------------------------- PAGE CONFIG --------------------------
st.set_page_config(page_title="Women's Clothing Reviews Dashboard", layout="wide")

# -------------------------- CUSTOM CSS ----------------------------
st.markdown("""
<style>
/* Remove white top strip */
header, .stAppViewContainer > .main, .block-container {
    background: linear-gradient(135deg, #1a237e, #283593, #3949ab);
    color: white !important;
}
footer, .st-emotion-cache-18ni7ap {
    display: none !important;
}

/* Neon title */
.title {
    text-align: center;
    font-size: 48px;
    font-weight: 800;
    color: #ffffff;
    text-shadow: 0 0 20px #00e5ff, 0 0 40px #2196f3;
    margin-bottom: 20px;
    animation: glow 2s ease-in-out infinite alternate;
}
@keyframes glow {
  from { text-shadow: 0 0 10px #00e5ff, 0 0 20px #2196f3; }
  to { text-shadow: 0 0 30px #00bcd4, 0 0 60px #82b1ff; }
}

/* Stylish container */
.stCard {
    background: rgba(255,255,255,0.1);
    border-radius: 15px;
    padding: 25px;
    margin-top: 15px;
    box-shadow: 0 0 20px rgba(0,0,0,0.3);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}
.stCard:hover {
    transform: scale(1.02);
    box-shadow: 0 0 30px rgba(0,0,0,0.4);
}
</style>
""", unsafe_allow_html=True)

# -------------------------- DATA LOADING ---------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("Womens_Clothing_Reviews.csv")
    df = df.dropna(subset=["Review Text"])
    return df

df = load_data()

st.markdown('<div class="title">👗 Women\'s Clothing Reviews Dashboard</div>', unsafe_allow_html=True)
st.success(f"✅ Data Loaded Successfully! Total Rows: {df.shape[0]}")

# -------------------------- SENTIMENT LOGIC ------------------------
def get_sentiment(rating):
    if rating >= 4:
        return "Positive"
    elif rating <= 2:
        return "Negative"
    else:
        return "Neutral"

df["Sentiment"] = df["Rating"].apply(get_sentiment)

# -------------------------- FILTERS -------------------------------
st.sidebar.header("✨ Filters")
selected_category = st.sidebar.selectbox("Select Clothing Category", ["All"] + sorted(df["Class Name"].dropna().unique().tolist()))
selected_sentiment = st.sidebar.multiselect("Filter by Sentiment", df["Sentiment"].unique(), default=df["Sentiment"].unique())

filtered_df = df.copy()
if selected_category != "All":
    filtered_df = filtered_df[filtered_df["Class Name"] == selected_category]
filtered_df = filtered_df[filtered_df["Sentiment"].isin(selected_sentiment)]

# -------------------------- VISUALIZATIONS -------------------------
st.markdown('<div class="stCard">', unsafe_allow_html=True)
st.subheader("📊 Sentiment Distribution")
fig1 = px.histogram(filtered_df, x="Sentiment", color="Sentiment",
                    color_discrete_map={"Positive": "#4CAF50", "Neutral": "#FFC107", "Negative": "#F44336"},
                    title="Sentiment Distribution")
st.plotly_chart(fig1, use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="stCard">', unsafe_allow_html=True)
st.subheader("⭐ Average Rating per Sentiment")
fig2 = px.bar(filtered_df.groupby("Sentiment", as_index=False)["Rating"].mean(),
              x="Sentiment", y="Rating", color="Sentiment",
              color_discrete_map={"Positive": "#4CAF50", "Neutral": "#FFC107", "Negative": "#F44336"},
              title="Average Rating by Sentiment")
st.plotly_chart(fig2, use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="stCard">', unsafe_allow_html=True)
st.subheader("👗 Top 10 Reviewed Clothing Categories")
top_categories = filtered_df["Class Name"].value_counts().nlargest(10).reset_index()
top_categories.columns = ["Category", "Review Count"]
fig3 = px.bar(top_categories, x="Category", y="Review Count", color="Review Count",
              color_continuous_scale="Blues", title="Top 10 Clothing Categories by Review Count")
st.plotly_chart(fig3, use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="stCard">', unsafe_allow_html=True)
st.subheader("💬 Word Cloud of Reviews")
text = " ".join(filtered_df["Review Text"].astype(str).tolist())
wordcloud = WordCloud(width=1200, height=500, background_color="black", colormap="cool").generate(text)
fig, ax = plt.subplots(figsize=(12, 6))
ax.imshow(wordcloud, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)
st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="stCard">', unsafe_allow_html=True)
st.subheader("🕒 Review Length Distribution")
filtered_df["Review Length"] = filtered_df["Review Text"].apply(len)
fig5 = px.histogram(filtered_df, x="Review Length", nbins=30, title="Distribution of Review Lengths", color_discrete_sequence=["#90CAF9"])
st.plotly_chart(fig5, use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="stCard">', unsafe_allow_html=True)
st.subheader("💡 Explore Interactive Data")
st.dataframe(filtered_df[["Clothing ID", "Age", "Rating", "Title", "Review Text", "Sentiment", "Class Name"]].head(100))
st.markdown('</div>', unsafe_allow_html=True)
