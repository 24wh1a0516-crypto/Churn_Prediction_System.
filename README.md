# 📊 Customer Churn Prediction System

## 🚀 Overview
Customer churn is a major challenge in the telecom industry, where retaining customers is far more cost-effective than acquiring new ones.

This project delivers an **end-to-end Machine Learning solution** to predict customer churn using the **Telco Customer Churn dataset**.  
By leveraging a **CatBoost Classifier**, the system identifies customers likely to leave, enabling proactive retention strategies.

---

## ✨ Key Features
- 🔮 **Predictive Modeling**  
  High-recall classification to identify potential churners.

- ⚡ **REST API**  
  Fast and scalable backend using **FastAPI**.

- 🖥 **Interactive UI**  
  User-friendly dashboard built with **Streamlit**.

- 📊 **Feature Importance**  
  Understand key factors influencing churn.

---

## 🧠 Model Performance

| Metric                  | Value |
|------------------------|------|
| Recall (Churn Class)   | 88%  |
| Accuracy               | 71%  |
| Precision              | 47%  |

> ⚠️ **Note:**  
> The model is optimized for **Recall**, prioritizing the identification of churners.  
> Missing a churner (False Negative) is more costly than incorrectly flagging a loyal customer (False Positive).

---

## 📂 Project Structure

```
churn-prediction/
│
├── backend/
│   ├── main.py          # FastAPI application
│   └── model.cbm        # Pre-trained CatBoost model
│
├── frontend/
│   └── app.py           # Streamlit interface
│
├── models/
│   └── churn_model.pkl           # Streamlit interface
│   └── features.pkl           # Streamlit interface
│
├── requirements.txt      # Project dependencies
└── README.md
```

---

## 🛠 Tech Stack

- **Language:** Python  
- **Data Science:** Pandas, NumPy, Scikit-learn  
- **Machine Learning:** CatBoost  
- **Backend:** FastAPI (Uvicorn)  
- **Frontend:** Streamlit  

---

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/churn-prediction.git
cd churn-prediction
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Backend (FastAPI)
```bash
cd backend
python -m uvicorn main:app --reload
```

API will be available at: http://127.0.0.1:8000

---

### 4. Run the Frontend (Streamlit)
Open a new terminal:

```bash
cd frontend
python -m streamlit run app.py   
```

UI will be available at: http://localhost:8501

---

## 🔮 API Usage

### Endpoint
```
POST /predict
```

### Example Request
```json
{
  "tenure": 5,
  "MonthlyCharges": 80,
  "Contract": "Month-to-month",
  "InternetService": "Fiber optic",
  "TechSupport": "No",
  "PaymentMethod": "Electronic check",
  "OnlineSecurity": "No",
  "SeniorCitizen": 0,
  "Dependents": "No"
}
```

---

## 👩‍💻 Authors

- **Tummanapalli Keerthi** — BVRIT Hyderabad  
- **Gangumolu Kalyani** — BVRIT Hyderabad  

---

## ⭐ Support

If you found this project helpful:

- ⭐ Star the repository  
- 🍴 Fork it  
- 🤝 Contribute  
