import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Ensure NLTK data is downloaded
# nltk.download('stopwords')
# nltk.download('wordnet')
# nltk.download('omw-1.4')

class TextPreprocessor:
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self.all_stopwords = stopwords.words('english')

    def clean_text(self, text):
        """
        Clean and preprocess text:
        - Lowercase
        - Remove non-alphabetic characters
        - Stop-word removal
        - Lemmatization
        """
        if not text:
            return ""
            
        # Lowercase & remove non-alpha
        text = re.sub('[^a-zA-Z]', ' ', text.lower())
        
        # Tokenize & lemmatize
        words = text.split()
        processed_words = [self.lemmatizer.lemmatize(word) for word in words if word not in self.all_stopwords]
        
        return ' '.join(processed_words)

# Singleton instance for high-efficiency recycling
preprocessor = TextPreprocessor()
