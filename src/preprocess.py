import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

try:
    nltk.download('punkt', quiet=True)
    nltk.download('stopwords', quiet=True)
    nltk.download('wordnet', quiet=True)
    nltk.download('averaged_perceptron_tagger', quiet=True)
except:
    pass

class AdvancedPreprocessor:
    def __init__(self):
        try:
            from nltk.stem import WordNetLemmatizer
            self.lemmatizer = WordNetLemmatizer()
            self.use_lemmatizer = True
        except:
            self.use_lemmatizer = False
        
        try:
            self.stop_words = set(stopwords.words('english'))
        except:
            self.stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should'}
        
        # CRITICAL: Keep sentiment-carrying words even if they're stopwords
        self.sentiment_words_to_keep = {
            'not', 'no', 'never', 'very', 'too', 'more', 'most', 'best', 'worst',
            'good', 'bad', 'great', 'terrible', 'excellent', 'poor', 'amazing',
            'awful', 'wonderful', 'horrible', 'fantastic', 'boring', 'interesting',
            'love', 'hate', 'like', 'dislike', 'above', 'below', 'up', 'down',
            'better', 'worse', 'all', 'nothing', 'everything', 'always', 'never'
        }
        
        # Remove sentiment words from stopwords
        self.stop_words = self.stop_words - self.sentiment_words_to_keep
    
    def clean_text(self, text):
        if not isinstance(text, str):
            return ""
        text = text.lower()
        text = re.sub(r'http\S+|www\S+|https\S+', '', text)
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        text = re.sub(r'\s+', ' ', text).strip()
        return text
    
    def tokenize_and_lemmatize(self, text):
        try:
            tokens = word_tokenize(text)
        except:
            tokens = text.split()
        
        if self.use_lemmatizer:
            try:
                tokens = [self.lemmatizer.lemmatize(word) for word in tokens if word not in self.stop_words]
            except:
                tokens = [word for word in tokens if word not in self.stop_words]
        else:
            tokens = [word for word in tokens if word not in self.stop_words]
        
        return tokens
    
    def preprocess(self, text):
        cleaned = self.clean_text(text)
        tokens = self.tokenize_and_lemmatize(cleaned)
        return ' '.join(tokens)
