import streamlit as st
import pickle
import re 
import nltk
from nltk.corpus import stopwords

# Rest of your code...
# 1. Load the saved "Brain"
with open('svm_model.pkl', 'rb') as f:
    model = pickle.load(f)
with open('tfidf_vectorizer.pkl', 'rb') as f:
    tfidf = pickle.load(f)

# 2. Re-use your cleaning function
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'[^a-z\s]', '', text)
    return text

# 3. Streamlit UI
st.title(" Spam Shield")
st.write("Type a message below to check if it is a Normal mail or Spam.")

user_input = st.text_area("Enter message here:")

if st.button("Predict"):
    if user_input:
        # Preprocess
        cleaned = clean_text(user_input)
        # Vectorize (Using .transform() only!)
        vectorized = tfidf.transform([cleaned])
        # Predict
        prediction = model.predict(vectorized)
        
        # Display Result
        if prediction[0] == 1:
            st.error("🚨 This looks like SPAM!")
        else:
            st.success("✅ This is a safe HAM message.")
    else:
        st.warning("Please enter some text first.")