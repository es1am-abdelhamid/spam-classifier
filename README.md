# SMS & Email Spam Detectionr

**Author:** Eslam Abdelhamid OR Eslam A.Abd El-Razek  
**Author Contact:** eslamelshick@gmail.com 


## Project Description

This project is a **Spam Classifier** that detects whether a given text or email is **spam** or **ham (not spam)**.  
The application uses **Machine Learning** with **SVM** and **TF-IDF** vectorization.  
It also includes a **Streamlit app** to make the classifier interactive.

## Files Description

| File Name | Description |
|-----------|-------------|
| `email_spam.ipynb` | Jupyter Notebook containing the **data exploration, preprocessing, and model training**. |
| `spam_app.py` | The **Streamlit application** that runs the classifier interactively. Users can input text or email and get a prediction. |
| `svm_model.pkl` | The trained **SVM model** used for predictions. |
| `tfidf_vectorizer.pkl` | The **TF-IDF vectorizer** used to transform text data into numerical features. |
| `spam.csv` | Original dataset used for training the model (spam vs ham). |
| `data.xlsx` | Optional extra data used in preprocessing or analysis. |
| `ham.png` / `spam.png` | Example images or visualizations (WordCloud, charts, etc.) |

##  How to Run the App

1. Make sure you have all dependencies installed:

```bash
pip install -r requirements.txt
Run the Streamlit app:
streamlit run spam_app.py
Open the browser, type a message or email in the input box, and click Predict to see if it is Spam ❌ or Ham ✅.
📌 Notes
The spam_app.py file is the main file to run the application via Streamlit.
The model (svm_model.pkl) and vectorizer (tfidf_vectorizer.pkl) must be in the same folder as the app for it to work correctly.
The project is trained on a basic spam dataset. For best results with emails from different sources, additional data may improve accuracy.







