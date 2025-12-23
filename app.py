import streamlit as st
import pandas as pd
import plotly.express as px
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

# Download the VADER lexicon (only happens once)
nltk.download('vader_lexicon')

st.set_page_config(page_title="DeepTrust", layout="wide")
st.title("🛡️ DeepTrust: Universal Sentiment Engine")

# --- INITIALIZE VADER ---
sid = SentimentIntensityAnalyzer()

def get_vader_sentiment(text):
    if not isinstance(text, str): return "Neutral"
    # VADER gives a 'compound' score from -1 to 1
    score = sid.polarity_scores(text)['compound']
    if score >= 0.05: return "Positive"
    elif score <= -0.05: return "Negative"
    else: return "Neutral"

# --- FILE UPLOADER ---
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    # Use session state so data persists during dropdown changes
    if 'raw_df' not in st.session_state:
        st.session_state.raw_df = pd.read_csv(uploaded_file)
        st.session_state.analyzed_df = None

    df = st.session_state.raw_df
    column_names = df.columns.tolist()
    
    col_a, col_b = st.columns(2)
    with col_a:
        text_col = st.selectbox("Select Text Column (Feedback):", column_names)
    with col_b:
        category_col = st.selectbox("Analyze by Category (Histogram):", ["None"] + column_names)

    if st.button("Run Audit"):
        with st.spinner("Analyzing..."):
            # Create a copy so we don't overwrite the raw data
            analysis_df = df.copy()
            analysis_df['Sentiment'] = analysis_df[text_col].apply(get_vader_sentiment)
            st.session_state.analyzed_df = analysis_df

    # --- DISPLAY RESULTS ---
    if st.session_state.analyzed_df is not None:
        working_df = st.session_state.analyzed_df
        
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("📊 Overall Health")
            fig = px.pie(working_df, names='Sentiment', hole=0.4, 
                         color='Sentiment',
                         color_discrete_map={'Positive': '#2ecc71', 'Negative': '#e74c3c', 'Neutral': '#95a5a6'})
            st.plotly_chart(fig, use_container_width=True)
        
        with c2:
            st.subheader(f"📈 Breakdown by {category_col}")
            if category_col != "None":
                fig2 = px.histogram(working_df, x=category_col, color="Sentiment", barmode='group',
                                    color_discrete_map={'Positive': '#2ecc71', 'Negative': '#e74c3c', 'Neutral': '#95a5a6'})
                st.plotly_chart(fig2, use_container_width=True)
            else:
                st.info("Select a category in the dropdown to see the histogram.")

        st.subheader("📋 Master Audit Log")
        st.dataframe(working_df, use_container_width=True)