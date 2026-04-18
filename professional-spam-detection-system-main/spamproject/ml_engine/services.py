import os
import pickle
import numpy as np
from xgboost import XGBClassifier
from django.conf import settings
from .pipelines import preprocessor

class SpamDetectionService:
    _instance = None
    _model = None
    _vectorizer = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(SpamDetectionService, cls).__new__(cls)
            cls._instance._initialize()
        return cls._instance

    def _initialize(self):
        """
        Load model and vectorizer once at startup.
        - Uses native XGBoost JSON for model.
        - Uses Pickle for vectorizer.
        """
        # Paths relative to the project structure
        model_name = 'spam_model.json'
        vectorizer_name = 'vectorizer.pkl'
        
        # Ensure we use an absolute base directory for reliable lookups
        model_path = os.path.abspath(os.path.join(settings.BASE_DIR, 'ml_engine', 'models', model_name))
        vectorizer_path = os.path.abspath(os.path.join(settings.BASE_DIR, 'ml_engine', 'models', vectorizer_name))

        print(f"INFO: Attempting to load models from:\n - {model_path}\n - {vectorizer_path}")

        try:
            if not os.path.exists(model_path) or not os.path.exists(vectorizer_path):
                raise FileNotFoundError(f"One or more model files missing at {os.path.dirname(model_path)}")

            # Load XGBoost model from JSON (Native format)
            self._model = XGBClassifier()
            self._model.load_model(model_path)
            
            # Load Vectorizer from pickle
            with open(vectorizer_path, 'rb') as f:
                self._vectorizer = pickle.load(f)
            print(f"SUCCESS: Professional Spam model loaded successfully.")
        except Exception as e:
            print(f"CRITICAL: Failed to load professional models. ERROR: {e}")
            self._model = None
            self._vectorizer = None

    def predict(self, text):
        """
        Main inference function:
        Returns: (prediction, confidence)
        """
        if not self._model or not self._vectorizer:
            return None, 0.0

        # Preprocess text
        cleaned_text = preprocessor.clean_text(text)
        
        # Vectorize
        vector = self._vectorizer.transform([cleaned_text])
        
        # Predict Class
        prediction = self._model.predict(vector)[0]
        
        # Predict Probabilities (Confidence)
        # get_booster() used for probabilities in native format
        proba = self._model.predict_proba(vector)[0]
        confidence = proba[prediction] * 100
        
        result_label = "Spam Mail Detected" if prediction == 1 else "This is Not Spam"
        
        return result_label, round(confidence, 2)

# Singleton service instance
spam_service = SpamDetectionService()
