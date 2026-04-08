import streamlit as st
import pandas as pd
import plotly.express as px
from transformers import pipeline
import torch

# Page config
st.set_page_config(page_title="FinSentix - Financial Sentiment Analyzer", layout="wide")
st.title("📰 FinSentix: Financial News Sentiment Analyzer")
st.markdown("**AI-powered tool for investment research & transaction intelligence** — Perfect for analyzing market sentiment on Kenyan stocks, banks, remittances, and more.")

# Load FinBERT model (finance-specific)
@st.cache_resource   #loads once
def load_model():
    return pipeline("sentiment-analysis", model="ProsusAI/finbert")

sentiment_pipeline = load_model()

# Tabs for better UX
tab1, tab2, tab3 = st.tabs(["Single Headline Analysis", "Batch Analysis (CSV)", "Kenya-Focused Examples"])

with tab1:
    st.subheader("Analyze Single News Headline")
    text = st.text_area("Paste any financial news headline or short article snippet:", 
                        placeholder="Safaricom shares rise after strong M-Pesa growth in Q1 2026")
    
    if st.button("Analyze Sentiment", type="primary"):
        if text.strip():
            with st.spinner("Analyzing with FinBERT (Finance-specialized model)..."):
                result = sentiment_pipeline(text)[0]
                label = result['label']
                score = result['score']
                
                # Nice display
                if label == "positive":
                    st.success(f"📈 **Positive** Sentiment (Confidence: {score:.1%})")
                elif label == "negative":
                    st.error(f"📉 **Negative** Sentiment (Confidence: {score:.1%})")
                else:
                    st.info(f"➖ **Neutral** Sentiment (Confidence: {score:.1%})")
                
                st.write("**Raw Output:**", result)
        else:
            st.warning("Please enter some text.")

with tab2:
    st.subheader("Batch Analysis from CSV")
    st.write("Upload a CSV file with a column named **'headline'**")
    uploaded_file = st.file_uploader("Upload CSV", type=["csv"])
    
    if uploaded_file:
        df = pd.read_csv(uploaded_file)
        if 'headline' in df.columns:
            with st.spinner("Running FinBERT on all headlines..."):
                results = sentiment_pipeline(df['headline'].tolist())
                df['sentiment'] = [r['label'] for r in results]
                df['confidence'] = [r['score'] for r in results]
            
            st.success(f"Analyzed {len(df)} headlines!")
            st.dataframe(df, use_container_width=True)
            
            # Visualizations
            col1, col2 = st.columns(2)
            with col1:
                fig = px.pie(df, names='sentiment', title="Sentiment Distribution")
                st.plotly_chart(fig, use_container_width=True)
            with col2:
                fig2 = px.histogram(df, x='confidence', color='sentiment', title="Confidence Scores")
                st.plotly_chart(fig2, use_container_width=True)
            
            # Summary for investment insight
            st.subheader("Investment Insight Summary")
            pos_count = (df['sentiment'] == 'positive').sum()
            neg_count = (df['sentiment'] == 'negative').sum()
            st.write(f"**Positive headlines:** {pos_count} | **Negative:** {neg_count}")
            if pos_count > neg_count:
                st.success("Overall market sentiment appears **bullish** — potential buying opportunity.")
            elif neg_count > pos_count:
                st.error("Overall market sentiment appears **bearish** — caution advised.")
        else:
            st.error("CSV must contain a column named 'headline'")

with tab3:
    st.subheader("Kenya & Diaspora Relevant Examples")
    examples = [
        "Safaricom reports 15 percent growth in M-Pesa transactions amid strong diaspora remittances",
        "Equity Bank shares drop after announcement of higher loan provisions in 2026",
        "Kenyan shilling weakens against USD affecting cross-border investments",
        "HELB loan disbursement delayed causing financial strain on university students",
        "Government partners with international firms for new real estate projects in Nairobi",
        "Bitcoin adoption rises among Kenyan youth and diaspora investors"
    ]
    
    for ex in examples:
        if st.button(ex, key=ex):
            result = sentiment_pipeline(ex)[0]
            st.write(f"**Sentiment:** {result['label'].upper()} (Confidence: {result['score']:.1%})")

# Footer with relevance to Vunoh
st.markdown("---")
st.write("This tool demonstrates how AI can power **investment research pipelines** and **transaction intelligence** by quickly gauging market sentiment from news — helping automate insights for diaspora investments, real estate advisory, and financial reporting.")