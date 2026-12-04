🚀 Customer Feedback Analyzer
An AI-powered application that analyzes customer reviews and automatically classifies them as Positive, Negative, or Neutral, assigns a sentiment score, identifies the main theme, and stores results in a SQLite database.

📌 Features
Analyze customer reviews using Google Gemini AI
Sentiment classification:
Positive
Negative
Neutral
Sentiment scoring (1–5)
Theme extraction (e.g., delivery, quality, service, price)
Interactive Streamlit dashboard
FastAPI backend API
SQLite database for storing analysis history
View previously analyzed reviews

🛠️ Tech Stack
Python
FastAPI
Streamlit
Google Gemini API
Pydantic
SQLite
Requests

📂 Project Structure
customer_feedback_analyzer/
│
├── app.py               # Streamlit frontend
├── main.py              # FastAPI backend
├── database.py          # Database operations
├── feedback.db          # SQLite database
├── pyproject.toml       # Project dependencies
├── README.md
└── sample_review.txt

⚙️ How It Works
User enters one or more customer reviews in the Streamlit interface.
Streamlit sends each review to the FastAPI backend.
FastAPI uses Google Gemini AI to analyze the review.
Gemini returns:
Sentiment label
Sentiment score
Main theme
Results are stored in SQLite.
Previous analysis history is displayed in the dashboard.

📊 Output Example
Input Review
The delivery was fast and the product quality was excellent.
Output
{
  "label": "positive",
  "score": 5,
  "theme": "delivery"
}
🚀 Installation
1. Clone Repository
git clone https://github.com/SuryapratapSinghRajput/customer_feedback_analyzer.git
cd customer-feedback-analyzer

2. Create Virtual Environment
python -m venv .venv

3. Activate Environment
Windows:
.venv\Scripts\activate


4. Install Dependencies
pip install -r requirements.txt
or

uv sync

🔑 Configure Gemini API Key
Create a .env file:
GEMINI_API_KEY=your_api_key_here
Then load it in your backend application.

▶️ Run FastAPI Backend
uvicorn main:app --reload
Backend URL:
http://127.0.0.1:8000

▶️ Run Streamlit Frontend
streamlit run app.py
Frontend URL:
http://localhost:8501

🗄️ Database Schema
CREATE TABLE feedback (
    id INTEGER PRIMARY KEY,
    review TEXT,
    label TEXT,
    score INTEGER,
    theme TEXT
);

📈 Future Improvements
Batch review analysis
Sentiment visualization charts
Export results to CSV/Excel
User authentication
Cloud deployment
Multi-language support

👨‍💻 Author
Suryapratap Singh Rajput


📄 License
This project is licensed under the MIT License