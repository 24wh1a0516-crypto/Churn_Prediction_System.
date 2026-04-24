📊 Customer Churn Prediction Using Machine Learning
A machine learning project that predicts whether a telecom customer is likely to churn. This helps businesses identify at-risk customers and take proactive retention measures.

🚀 Overview
Customer churn is a major challenge in the telecom industry. Acquiring new customers is more expensive than retaining existing ones.
This project uses the Telco Customer Churn dataset to build a predictive model that classifies customers as likely to churn or not.
The system includes:


Data preprocessing & feature engineering


Model training using CatBoost


Backend API using FastAPI


Frontend interface using Streamlit



🧠 Model Details


Algorithm: CatBoost Classifier


Accuracy: ~71%


Recall (Churn class): ~88%


Goal: Maximize recall to identify high-risk customers



📂 Project Structure
churn-prediction/│├── backend/│   ├── main.py│   ├── model.cbm│├── frontend/│   ├── app.py│├── data/│   ├── WA_Fn-UseC_-Telco-Customer-Churn.csv│├── notebooks/│   ├── churn_model.ipynb│├── requirements.txt└── README.md

⚙️ Installation
1. Clone the repository
git clone https://github.com/your-username/churn-prediction.gitcd churn-prediction
2. Install dependencies
pip install -r requirements.txt

▶️ Running the Project
Start Backend (FastAPI)
cd backenduvicorn main:app --reload
Backend will run at:
http://127.0.0.1:8000

Start Frontend (Streamlit)
cd frontendstreamlit run app.py

🔮 Example Prediction Input
{  "tenure": 5,  "MonthlyCharges": 80,  "Contract": "Month-to-month",  "InternetService": "Fiber optic",  "TechSupport": "No"}

📊 Features Used


Tenure


Monthly Charges


Contract Type


Internet Service


Tech Support


Payment Method


Online Security


Senior Citizen


Dependents



📈 Results
MetricValueAccuracy71%Recall88%Precision47%
High recall ensures that most churn-prone customers are correctly identified.

🛠 Tech Stack


Python


Pandas / NumPy


CatBoost


FastAPI


Streamlit




👩‍💻 Author
Tummanapalli Keerthi
B.Tech CSE — BVRIT Hyderabad
Gangumolu Kalyani
B,tech CSE - BVRIT Hyderabad


⭐ Support
If you found this project useful, consider giving it a ⭐ on GitHub!
