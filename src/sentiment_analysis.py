from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
import re

class AdvancedSentimentAnalyzer:
    def __init__(self):
        self.vader = SentimentIntensityAnalyzer()
        self.emotion_keywords = {
            'joy': ['happy', 'great', 'excellent', 'amazing', 'wonderful', 'fantastic', 'love', 'enjoy', 'pleased', 'delighted'],
            'anger': ['angry', 'hate', 'terrible', 'awful', 'worst', 'horrible', 'disgusting', 'furious', 'annoyed'],
            'sadness': ['sad', 'disappointed', 'unhappy', 'depressed', 'miserable', 'upset', 'discouraged'],
            'fear': ['afraid', 'scared', 'worried', 'anxious', 'nervous', 'concerned', 'frightened'],
            'surprise': ['surprised', 'shocked', 'unexpected', 'amazing', 'wow', 'astonished']
        }
        
        # Advanced NLP patterns
        self.negation_words = ['not', 'no', 'never', 'neither', 'nobody', 'nothing', 'nowhere', 'hardly', 'barely']
        self.intensifiers = ['very', 'extremely', 'absolutely', 'completely', 'totally', 'really', 'so', 'too']
        self.diminishers = ['slightly', 'somewhat', 'fairly', 'rather', 'quite', 'pretty']
    
    def textblob_sentiment(self, text):
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        if polarity > 0.1:
            return 'Positive', polarity
        elif polarity < -0.1:
            return 'Negative', polarity
        return 'Neutral', polarity
    
    def vader_sentiment(self, text):
        scores = self.vader.polarity_scores(text)
        compound = scores['compound']
        if compound >= 0.05:
            return 'Positive', compound
        elif compound <= -0.05:
            return 'Negative', compound
        return 'Neutral', compound
    
    def apply_linguistic_rules(self, text, base_score):
        """Apply advanced NLP rules for better accuracy"""
        words = text.lower().split()
        modified_score = base_score
        
        # Negation handling
        for i, word in enumerate(words):
            if word in self.negation_words and i < len(words) - 1:
                modified_score *= -0.5  # Flip and reduce intensity
        
        # Intensifier detection
        intensifier_count = sum(1 for word in words if word in self.intensifiers)
        if intensifier_count > 0:
            modified_score *= (1 + 0.2 * intensifier_count)
        
        # Diminisher detection
        diminisher_count = sum(1 for word in words if word in self.diminishers)
        if diminisher_count > 0:
            modified_score *= (1 - 0.15 * diminisher_count)
        
        # Exclamation marks boost
        exclamation_count = text.count('!')
        if exclamation_count > 0:
            modified_score *= (1 + 0.1 * min(exclamation_count, 3))
        
        # Question marks (often indicate uncertainty)
        question_count = text.count('?')
        if question_count > 0:
            modified_score *= 0.9
        
        # Clamp score between -1 and 1
        return max(-1, min(1, modified_score))
    
    def ensemble_sentiment(self, text):
        tb_sent, tb_score = self.textblob_sentiment(text)
        vader_sent, vader_score = self.vader_sentiment(text)
        
        # Weighted ensemble (VADER gets more weight for short text)
        text_length = len(text.split())
        vader_weight = 0.6 if text_length < 10 else 0.5
        textblob_weight = 1 - vader_weight
        
        avg_score = (tb_score * textblob_weight + vader_score * vader_weight)
        
        # Apply linguistic rules
        final_score = self.apply_linguistic_rules(text, avg_score)
        
        if final_score > 0.1:
            return 'Positive', final_score
        elif final_score < -0.1:
            return 'Negative', final_score
        return 'Neutral', final_score
    
    def detect_emotions(self, text):
        text_lower = text.lower()
        emotions = {}
        
        for emotion, keywords in self.emotion_keywords.items():
            # Weighted scoring based on keyword strength
            score = 0
            for keyword in keywords:
                if keyword in text_lower:
                    # Check for negation before keyword
                    pattern = r'\b(' + '|'.join(self.negation_words) + r')\s+\w*\s*' + keyword
                    if re.search(pattern, text_lower):
                        score -= 0.5  # Negated emotion
                    else:
                        score += 1
            emotions[emotion] = max(0, score)
        
        return emotions
    
    def get_subjectivity(self, text):
        blob = TextBlob(text)
        return blob.sentiment.subjectivity
    
    def calculate_sentiment_strength(self, score):
        """Calculate how strong the sentiment is"""
        abs_score = abs(score)
        if abs_score > 0.7:
            return 'Very Strong'
        elif abs_score > 0.5:
            return 'Strong'
        elif abs_score > 0.3:
            return 'Moderate'
        elif abs_score > 0.1:
            return 'Weak'
        return 'Neutral'
    
    def analyze_comprehensive(self, text):
        """Main analysis method"""
        sentiment, score = self.ensemble_sentiment(text)
        emotions = self.detect_emotions(text)
        subjectivity = self.get_subjectivity(text)
        
        return {
            'sentiment': sentiment,
            'score': score,
            'confidence': abs(score),
            'emotions': emotions,
            'subjectivity': subjectivity
        }
    
    def analyze_with_process(self, text, preprocessed_text):
        """Analyze text and return detailed process steps"""
        process_steps = {
            'original_text': text,
            'preprocessing': {
                'step1_lowercase': text.lower(),
                'step2_cleaned': preprocessed_text,
                'step3_tokenized': preprocessed_text.split(),
                'step4_stopwords_removed': 'Applied during preprocessing',
                'step5_lemmatized': 'Applied during preprocessing'
            },
            'textblob_analysis': {},
            'vader_analysis': {},
            'linguistic_rules': {},
            'emotion_detection': {},
            'final_calculation': {}
        }
        
        # TextBlob Analysis
        blob = TextBlob(preprocessed_text)
        tb_polarity = blob.sentiment.polarity
        tb_subjectivity = blob.sentiment.subjectivity
        
        process_steps['textblob_analysis'] = {
            'polarity_score': round(tb_polarity, 3),
            'subjectivity_score': round(tb_subjectivity, 3),
            'classification': 'Positive' if tb_polarity > 0.1 else 'Negative' if tb_polarity < -0.1 else 'Neutral',
            'explanation': f"TextBlob estimates sentiment using predefined lexicon and basic rules. Score: {tb_polarity:.3f}"
        }
        
        # VADER Analysis
        vader_scores = self.vader.polarity_scores(preprocessed_text)
        vader_compound = vader_scores['compound']
        
        process_steps['vader_analysis'] = {
            'positive': vader_scores['pos'],
            'negative': vader_scores['neg'],
            'neutral': vader_scores['neu'],
            'compound': round(vader_compound, 3),
            'classification': 'Positive' if vader_compound >= 0.05 else 'Negative' if vader_compound <= -0.05 else 'Neutral',
            'explanation': f"VADER analyzed lexicon and context. Compound score: {vader_compound:.3f}"
        }
        
        # Ensemble Calculation
        text_length = len(preprocessed_text.split())
        vader_weight = 0.6 if text_length < 10 else 0.5
        textblob_weight = 1 - vader_weight
        
        avg_score = (tb_polarity * textblob_weight + vader_compound * vader_weight)
        
        process_steps['ensemble_calculation'] = {
            'text_length': text_length,
            'textblob_weight': textblob_weight,
            'vader_weight': vader_weight,
            'weighted_average': round(avg_score, 3),
            'calculation': f"({tb_polarity:.3f} × {textblob_weight}) + ({vader_compound:.3f} × {vader_weight}) = {avg_score:.3f}"
        }
        
        # Linguistic Rules Analysis
        words = preprocessed_text.lower().split()
        rules_applied = []
        modified_score = avg_score
        
        # Check negations
        negations_found = [word for word in words if word in self.negation_words]
        if negations_found:
            modified_score *= -0.5
            rules_applied.append(f"Negation detected: {negations_found} → Score flipped and reduced")
        
        # Check intensifiers
        intensifiers_found = [word for word in words if word in self.intensifiers]
        if intensifiers_found:
            boost = 1 + 0.2 * len(intensifiers_found)
            modified_score *= boost
            rules_applied.append(f"Intensifiers found: {intensifiers_found} → Score boosted by {(boost-1)*100:.0f}%")
        
        # Check diminishers
        diminishers_found = [word for word in words if word in self.diminishers]
        if diminishers_found:
            reduction = 1 - 0.15 * len(diminishers_found)
            modified_score *= reduction
            rules_applied.append(f"Diminishers found: {diminishers_found} → Score reduced by {(1-reduction)*100:.0f}%")
        
        # Punctuation effects
        exclamation_count = text.count('!')
        if exclamation_count > 0:
            boost = 1 + 0.1 * min(exclamation_count, 3)
            modified_score *= boost
            rules_applied.append(f"Exclamation marks ({exclamation_count}) → Score boosted by {(boost-1)*100:.0f}%")
        
        # Clamp score
        final_score = max(-1, min(1, modified_score))
        
        process_steps['linguistic_rules'] = {
            'original_score': round(avg_score, 3),
            'rules_applied': rules_applied,
            'final_score': round(final_score, 3),
            'explanation': f"Applied {len(rules_applied)} linguistic rules to adjust sentiment"
        }
        
        # Emotion Detection
        emotions = self.detect_emotions(text)
        dominant_emotion = max(emotions, key=emotions.get) if any(emotions.values()) else 'None'
        
        process_steps['emotion_detection'] = {
            'emotions_found': emotions,
            'dominant_emotion': dominant_emotion,
            'explanation': f"Detected emotions using keyword matching. Dominant: {dominant_emotion}"
        }
        
        # Final Classification
        if final_score > 0.1:
            final_sentiment = 'Positive'
        elif final_score < -0.1:
            final_sentiment = 'Negative'
        else:
            final_sentiment = 'Neutral'
        
        strength_score = abs(final_score)
        strength = self.calculate_sentiment_strength(final_score)
        
        process_steps['final_calculation'] = {
            'sentiment': final_sentiment,
            'strength_score': round(strength_score, 3),
            'strength': strength,
            'final_score': round(final_score, 3),
            'explanation': f"Final classification: {final_sentiment} with {strength.lower()} intensity ({strength_score:.3f})"
        }
        
        return process_steps