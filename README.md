# ☁️ CloudThrift AI: Cloud Cost Optimization Agent

CloudThrift AI is an intelligent FinOps agent engineered to continuously monitor cloud infrastructure telemetry, track utilization, and generate strategic recommendations to slash unnecessary enterprise cloud spend.

## 🚀 The Problem & Solution
* **The Problem:** Startups and engineering teams overspend thousands of dollars on AWS because unused resources, idle servers, and inefficient deployments go unnoticed.
* **The Solution:** CloudThrift AI scans your infrastructure log, highlights severe cost leaks, and provides a clear, formatted engineering report detailing exactly how to optimize your setup for up to 73% cost reduction.

## 🛠️ Tech Stack
* **Frontend Dashboard:** Streamlit
* **Data Processing:** Pandas DataFrames
* **Core Engine:** FinOps Intelligence Layer

## 📋 File Structure
* `app.py`: The core Streamlit web application layout and side-by-side dashboard UI.
* `analyzer.py`: The analytics engine that processes infrastructure logs and formats actionable remediation insights.
* `mock_data.py`: Simulates a live production cloud footprint containing over-provisioned servers and unattached volumes.
* `requirements.txt`: Manages clean, pre-compiled platform dependencies.

## 💻 How to Run Locally
1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/cloudthrift-ai.git](https://github.com/YOUR_USERNAME/cloudthrift-ai.git)
   Navigate into the directory and install dependencies:
   cd cloudthrift-ai
pip install -r requirements.txt
Run the Streamlit application:
streamlit run app.py
---

