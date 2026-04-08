import streamlit as st
import pandas as pd
import plotly.express as px
from transformers import pipeline

st.set_page_config(
    page_title="FinSentix | Financial Sentiment Analyzer",
    page_icon="📰",
    layout="wide"
)

st.title("📰 FinSentix: Financial News Sentiment Analyzer")
st.markdown("""
**AI tool for investment research & market intelligence**  
Built by Audrey Okumu — Demonstrating practical AI for financial automation and transaction intelligence.
""")

# Load FinBERT (cached for speed)
@st.cache_resource
def load_finbert():
    return pipeline("sentiment-analysis", model="ProsusAI/finbert")

sentiment_pipeline = load_finbert()

tab1, tab2, tab3 = st.tabs(["Single Analysis", "Batch CSV Analysis", "🇰🇪 Kenya & Diaspora Examples"])

with tab1:
    st.subheader("Analyze One Headline")
    text = st.text_area("Paste financial news headline or short text:", 
                        placeholder="Safaricom shares surge after strong M-Pesa performance in 2026", height=100)
    
    if st.button("🔍 Analyze Sentiment", type="primary"):
        if text.strip():
            with st.spinner("Analyzing with FinBERT (finance-specialized AI model)..."):
                result = sentiment_pipeline(text)[0]
                label = result['label'].capitalize()
                score = result['score']
                
                if label == "Positive":
                    st.success(f"📈 **{label}** Sentiment — Confidence: {score:.1%}")
                elif label == "Negative":
                    st.error(f"📉 **{label}** Sentiment — Confidence: {score:.1%}")
                else:
                    st.info(f"➖ **{label}** Sentiment — Confidence: {score:.1%}")
                
                st.caption(f"Raw model output: {result}")
        else:
            st.warning("Please enter a headline.")

with tab2:
    st.subheader("Batch Analysis")
    uploaded_file = st.file_uploader("Upload CSV file with a column named 'headline'", type=["csv"])
    
    if uploaded_file:
        df = pd.read_csv(uploaded_file)
        if 'headline' in df.columns:
            with st.spinner("Processing headlines with FinBERT..."):
                results = sentiment_pipeline(df['headline'].tolist())
                df['sentiment'] = [r['label'] for r in results]
                df['confidence'] = [r['score'] for r in results]
            
            st.dataframe(df, use_container_width=True)
            
            col1, col2 = st.columns(2)
            with col1:
                fig = px.pie(df, names='sentiment', title="Sentiment Distribution")
                st.plotly_chart(fig, use_container_width=True)
            with col2:
                fig2 = px.histogram(df, x='confidence', color='sentiment', title="Confidence Distribution")
                st.plotly_chart(fig2, use_container_width=True)
            
            pos = (df['sentiment'] == 'positive').sum()
            neg = (df['sentiment'] == 'negative').sum()
            st.info(f"**Summary:** {pos} Positive | {neg} Negative → Overall market signal: {'Bullish 📈' if pos > neg else 'Bearish 📉' if neg > pos else 'Neutral'}")
        else:
            st.error("Your CSV must have a column called **headline**")

with tab3:
    st.subheader("Try Kenya-Focused Examples")
    examples = [
        "Safaricom reports strong M-Pesa growth driven by diaspora remittances",
        "Equity Bank shares fall after increased non-performing loans",
        "Kenyan shilling weakens against dollar impacting cross-border investments",
        "HELB delays loan disbursements affecting university students",
        "New real estate projects in Nairobi attract international investors",
        "Bitcoin and crypto adoption rising among Kenyan youth and diaspora"
    ]
    
    for ex in examples:
        if st.button(ex, key=ex):
            result = sentiment_pipeline(ex)[0]
            label = result['label'].capitalize()
            score = result['score']
            st.write(f"**{label}** (Confidence: {score:.1%})")

st.markdown("---")

st.write("""
This project shows my ability to quickly build **AI agents** that support **investment research pipelines** and **transaction intelligence**. 
By analyzing sentiment on financial news (Kenyan stocks, banking, remittances), it automates insights that can make operations faster and more intelligent — exactly the kind of AI-first work Vunoh is looking for in the 12-week internship.
""")
