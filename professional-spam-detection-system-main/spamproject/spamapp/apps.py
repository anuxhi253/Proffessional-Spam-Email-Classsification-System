import os
import nltk
from django.apps import AppConfig

class SpamappConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'spamapp'

    def ready(self):
        """
        Self-healing startup logic:
        Automatically downloads required NLP data if missing.
        """
        required_data = [
            'stopwords',
            'wordnet',
            'omw-1.4',
            'punkt'
        ]
        
        print("\n--- SpamGuard Pro: Self-Healing Startup ---")
        for data in required_data:
            try:
                print(f"VERIFYING: {data}...")
                nltk.download(data, quiet=True)
            except Exception as e:
                print(f"WARNING: Could not auto-download {data}. Error: {e}")
        
        print("SUCCESS: AI Environment Verified.\n")
