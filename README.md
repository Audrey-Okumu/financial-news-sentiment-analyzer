# FinSentix: Financial News Sentiment Analyzer

**AI tool for investment research & market intelligence** — Built as part of preparation for Vunoh Global Services AI Internship.

## 🎯 Project Overview
This Streamlit web app uses **FinBERT** (a finance-specialized BERT model) to analyze the sentiment of financial news headlines. It helps quickly assess market mood for stocks, banking, remittances, and economic news — directly relevant to **investment research pipelines**, **financial reporting automation**, and **cross-border transaction intelligence**.

## ✨ Key Features
- Single headline analysis with high-accuracy FinBERT model
- Batch processing of multiple headlines via CSV upload
- Interactive visualizations (pie chart + confidence histogram)
- Automatic investment insight summary (bullish/bearish signals)
- Kenya-focused examples (Safaricom, Equity Bank, M-Pesa, HELB, remittances, etc.)
- Clean, professional UI with tabs

## 🛠️ Tech Stack
- **Python** + **Streamlit** (web interface)
- **Hugging Face Transformers** → FinBERT model (`ProsusAI/finbert`)
- **Pandas** + **Plotly** (data handling & visualizations)
- Deployed on Streamlit Community Cloud

## 🚀 Live Demo
[Add your deployed link here after deployment]

## 📸 Screenshots
(Add 2–3 screenshots here after deployment — e.g., main page, batch analysis, Kenya examples)

## Relevance to Vunoh Global
Vunoh connects the Kenyan diaspora to investment, real estate, and financial opportunities. This project shows I can build practical AI agents that automate sentiment analysis on news — a core part of intelligent investment research and productivity tools. It builds on my existing backend skills (Django, APIs, data modeling) and demonstrates fast learning of ML/NLP tools.

## How to Run Locally
```bash
git clone <https://github.com/Audrey-Okumu/financial-news-sentiment-analyzer.git>
cd financial-news-sentiment-analyzer
pip install -r requirements.txt
streamlit run app.py