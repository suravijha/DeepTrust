# 🛡️ DeepTrust: Universal Sentiment Engine

**DeepTrust** is a privacy-first, high-performance sentiment analysis tool designed for corporate trust and safety teams. It allows users to upload large-scale unstructured feedback (CSVs) and instantly visualize emotional trends, burnout risks, and departmental health without the data ever leaving the local environment.



## 🚀 Key Features
* **Universal CSV Support:** Dynamic schema mapping allows you to upload any CSV and select which columns to analyze.
* **VADER NLP Engine:** Optimized for short-form "micro-texts" (employee reviews, social comments) using intensity-aware heuristics.
* **Interactive Insights:** Cross-reference sentiment against categories (Department, Tenure, Location) using dynamic histograms.
* **Session State Management:** Built with high-efficiency state handling to ensure zero-latency UI updates during data filtering.
* **Privacy-Centric:** Local processing ensures sensitive corporate data is never sent to third-party LLM APIs.

## 🛠️ Tech Stack
* **Language:** Python 3.13
* **Framework:** Streamlit (UI & State Management)
* **Data Science:** Pandas (Data Transformation)
* **NLP:** NLTK (VADER Sentiment Analysis)
* **Visualization:** Plotly (Interactive Charts)

## 📦 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/suravijha/deeptrust.git
   cd deeptrust-pro

2. **Install Dependencies:**
    ```bash
    pip install streamlit pandas plotly nltk

3. **Generate Sample Data (Optional):**
    ```bash
    python generate_sample_data.py

4. **Run the app:**
    ```bash
    streamlit run app.py