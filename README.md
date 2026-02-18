# 🧠 Cognitive Fatigue Detection System

A Machine Learning project that predicts mental fatigue based on behavioral patterns such as typing speed, error rate, mouse movement variance, and session duration.

---

## 🚀 Project Overview

This system simulates behavioral data and trains a Random Forest classifier to predict cognitive states:

- 🟢 Focus  
- 🟡 Normal  
- 🔴 Fatigue  

The project includes:

- Synthetic dataset generation
- Model training & evaluation
- Saved trained model
- Streamlit-based interactive UI

---

## 📂 Project Structure

cognitive-fatigue-detection/
│
├── data/
├── models/
├── src/
│   ├── generate_data.py
│   └── train.py
├── ui/
│   └── app.py
├── requirements.txt
└── README.md

---

## 🧠 Features Used

- Typing Speed  
- Error Rate  
- Pause Frequency  
- Mouse Variance  
- Session Duration  

---

## ⚙️ Installation

pip install -r requirements.txt

---

## 🏃 Run the Project

1️⃣ Generate Dataset  
python src/generate_data.py  

2️⃣ Train Model  
python src/train.py  

3️⃣ Launch UI  
streamlit run ui/app.py  

---

## 📊 Model Details

- Algorithm: Random Forest  
- Evaluation: Accuracy & Classification Report  
- Model saved as: models/fatigue_model.pkl  

---

## 🔮 Future Improvements

- Real-time behavioral data collection  
- Time-series modeling (LSTM)  
- SHAP explainability  
- API deployment  
- Docker support  

---

## 👨‍💻 Author

Machine Learning Enthusiast

