import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import streamlit as st

# Streamlit UI
st.title("📩 Email Spam Detection")
st.write("Enter a message below to check if it's Spam or Not Spam.")

# Load dataset
#data = pd.read_csv(r"C:\Users\jyoti\OneDrive\Desktop\EmailSpamDetection\spam.csv", encoding='latin-1')
data = pd.read_csv("spam.csv", encoding='latin-1')
# Check and rename columns if needed
if 'v1' in data.columns and 'v2' in data.columns:
    data.rename(columns={'v1': 'Category', 'v2': 'Message'}, inplace=True)

# Keep only required columns
data = data[['Category', 'Message']]

# Drop duplicates
data.drop_duplicates(inplace=True)

# Replace text labels
data['Category'] = data['Category'].replace({'ham': 'Not Spam', 'spam': 'Spam'})

# Features and labels
X = data['Message']
y = data['Category']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Vectorization
cv = CountVectorizer(stop_words='english')
X_train_cv = cv.fit_transform(X_train)
X_test_cv = cv.transform(X_test)

# Train model
model = MultinomialNB()
model.fit(X_train_cv, y_train)

# Show model accuracy
st.write("✅ Model Accuracy:", model.score(X_test_cv, y_test))

# Prediction Function
def predict(message):
    input_message = cv.transform([message])

    result = model.predict(input_message)
    return result[0]

# User input for prediction
user_input = st.text_input("✉️ Type a message:")

if user_input:
    result = predict(user_input)
    if result == "Spam":
        st.error(f"🚨 Prediction: {result}")
    else:
        st.success(f"✅ Prediction: {result}")
