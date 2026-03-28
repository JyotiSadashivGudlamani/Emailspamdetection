# 📩 Email Spam Detection (Real-Time ML App)

An AI-based web application that detects whether a message is **Spam** or **Not Spam** using Machine Learning and Natural Language Processing (NLP).

---

## 🚀 Project Description

This project is built using a **dataset (spam.csv)** to train a machine learning model.  
Once trained, the system can classify **new user messages in real-time** through an interactive web interface.

---

## 🎯 Key Features

- ✅ Trained using a labeled dataset (spam/ham)
- ✅ Real-time message classification
- ✅ Simple and interactive UI using Streamlit
- ✅ Displays model accuracy
- ✅ Fast and lightweight ML model

---

## ⚙️ How It Works

### 🔹 Step 1: Training Phase
- The dataset (`spam.csv`) is loaded
- Text data is cleaned and processed
- Messages are converted into numerical form using **CountVectorizer**
- Model is trained using **Multinomial Naive Bayes**

### 🔹 Step 2: Real-Time Prediction
- User enters a new message
- Model instantly predicts:
  - **Spam**
  - **Not Spam**

---

## 🛠️ Tech Stack

- **Python**
- **Pandas**
- **Scikit-learn**
- **Streamlit**

---

## 📂 Project Structure
EmailSpamDetection/
│── spam.py # Main Streamlit application
│── spam.csv # Dataset used for training
│── README.md # Project documentation

---

## ▶️ How to Run the Project

### 1️⃣ Install Required Libraries
bash
python -m pip install pandas scikit-learn streamlit
### 2️⃣ Run the Application
python -m streamlit run spam.py

### 3️⃣ Open in Browser
http://localhost:8501


### 📊 Model Details
Algorithm: Multinomial Naive Bayes
Text Processing: CountVectorizer
Accuracy: ~95% (depends on dataset)

### Important Note
The model is trained using a dataset
After training, it performs real-time prediction on user input messages

### 🚀 Future Enhancements
🔹 Add spam probability score (%)
🔹 Improve UI design
🔹 Use advanced models (LSTM, BERT)
🔹 Connect with email APIs (Gmail)
🔹 Deploy the application online