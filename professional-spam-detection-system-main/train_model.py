import pandas as pd
import numpy as np
import pickle
import re
import os
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from xgboost import XGBClassifier

# Download necessary NLTK data (if not already downloaded)
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

# Initialize NLP tools
lemmatizer = WordNetLemmatizer()
all_stopwords = stopwords.words('english')

def clean_text(text):
    """
    Advanced text cleaning:
    - Lowercase
    - Remove non-alphabetic characters
    - Lemmatization for better root word extraction
    - Stop-word removal
    """
    # Lowercase & remove non-alpha
    text = re.sub('[^a-zA-Z]', ' ', text.lower())
    # Tokenize & lemmatize
    words = text.split()
    processed_words = [lemmatizer.lemmatize(word) for word in words if word not in all_stopwords]
    return ' '.join(processed_words)

def train_professional_model():
    print("--- Phase 2: Professional Model Training ---")
    
    # Load dataset
    print("Loading dataset...")
    data = pd.read_csv("spam.csv", encoding="latin-1")
    data = data[['v1','v2']]
    data.columns = ['label','message']
    data['label'] = data['label'].map({'ham': 0, 'spam': 1})

    # Advanced Preprocessing
    print("Cleaning text with Lemmatization (this ensures higher quality semantics)...")
    data['message'] = data['message'].apply(clean_text)

    # Feature extraction
    print("Extracting features with TF-IDF...")
    # Using bi-grams to capture text context better
    vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1, 2))
    X = vectorizer.fit_transform(data['message'])
    y = data['label']

    # Train/Test Split (fixed random state for reproducibility)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train XGBoost model
    print("Training XGBoost with class imbalance handling...")
    # Calculate scale_pos_weight
    scale_weight = float(len(y_train[y_train == 0])) / len(y_train[y_train == 1])
    
    model = XGBClassifier(
        scale_pos_weight=scale_weight,
        learning_rate=0.1,
        max_depth=7,
        n_estimators=200,
        use_label_encoder=False,
        eval_metric='logloss'
    )
    model.fit(X_train, y_train)

    # Professional Evaluation
    print("\nTraining Metrics:")
    pred = model.predict(X_test)
    print(f"Accuracy: {accuracy_score(y_test, pred):.4f}")
    print("\nDeep Evaluation:\n", classification_report(y_test, pred))
    
    # Save Model Artifacts
    print("\nSaving model as professional artifacts...")
    # Professional practice: native XGBoost JSON format
    model.save_model("spam_model.json")
    
    # Still need pickle for the vectorizer (standard for sklearn)
    with open("vectorizer.pkl", "wb") as f:
        pickle.dump(vectorizer, f)
        
    print("SUCCESS: Model saved as spam_model.json & vectorizer.pkl")

if __name__ == "__main__":
    train_professional_model()
