# FinSentix: Financial News Sentiment Analyzer

**AI tool for investment research & market intelligence** — Built as part of preparation for Vunoh Global Services AI Internship.

![App Demo](images/app_main.png)

## 🎯 Project Overview
This Streamlit web app uses **FinBERT** (a finance-specialized BERT model) to analyze the sentiment of financial news headlines. It helps quickly assess market mood for stocks, banking, remittances, and economic news — directly relevant to **investment research pipelines**, **financial reporting automation**, and **cross-border transaction intelligence**.


## Features

### 1. Single Headline Analysis
Analyze individual financial news headlines instantly.

![Single Analysis](images/tab1_analysis.png)

### 2. Batch CSV Processing
Upload multiple headlines and get sentiment distribution.

![Batch Analysis](images/tab2_batch.png)
*Sentiment distribution pie chart and confidence histogram*

### 3. Kenya-Focused Examples
Pre-loaded examples for local market analysis.

![Kenya Examples](images/tab3_kenya.png)


## Results Example

| Headline | Sentiment | Confidence |
|----------|-----------|------------|
| Safaricom reports 15% growth | Positive | 94.2% |
| Equity Bank shares drop | Negative | 87.5% |
| Kenyan shilling weakens | Negative | 76.3% |

## Screenshots Gallery

<div align="center">
  <img src="images/app_main.png" width="45%" alt="Main Dashboard">
  <img src="images/tab1_analysis.png" width="45%" alt="Analysis">
</div>

## 🛠️ Tech Stack
- **Python** + **Streamlit** (web interface)
- **Hugging Face Transformers** → FinBERT model (`ProsusAI/finbert`)
- **Pandas** + **Plotly** (data handling & visualizations)
- Deployed on Streamlit Community Cloud

## 🚀 Live Demo
[[Sentiment Analyzer](https://financial-news-sentiment-analyzergit.streamlit.app/)]


## Relevance to Vunoh Global
Vunoh connects the Kenyan diaspora to investment, real estate, and financial opportunities. This project shows I can build practical AI agents that automate sentiment analysis on news — a core part of intelligent investment research and productivity tools. It builds on my existing backend skills (Django, APIs, data modeling) and demonstrates fast learning of ML/NLP tools.

## How to Run Locally
```bash
git clone <https://github.com/Audrey-Okumu/financial-news-sentiment-analyzer.git>
cd financial-news-sentiment-analyzer
pip install -r requirements.txt
streamlit run app.py