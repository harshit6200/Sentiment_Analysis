import numpy as np
import pandas as pd
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
from functools import lru_cache
import pickle
import hashlib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import LatentDirichletAllocation
from sklearn.cluster import KMeans
from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import re
import time

class ScalableSentimentAnalyzer:
    def __init__(self, cache_size=1000, n_workers=4):
        self.vader = SentimentIntensityAnalyzer()
        self.cache_size = cache_size
        self.n_workers = n_workers
        
        # Enhanced emotion keywords with weights
        self.emotion_keywords = {
            'joy': {'happy': 1.0, 'great': 0.8, 'excellent': 1.0, 'amazing': 1.0, 'wonderful': 0.9, 
                   'fantastic': 1.0, 'love': 0.9, 'enjoy': 0.7, 'pleased': 0.6, 'delighted': 0.8},
            'anger': {'angry': 1.0, 'hate': 1.0, 'terrible': 0.9, 'awful': 0.9, 'worst': 1.0, 
                     'horrible': 0.9, 'disgusting': 0.8, 'furious': 1.0, 'annoyed': 0.6},
            'sadness': {'sad': 1.0, 'disappointed': 0.8, 'unhappy': 0.7, 'depressed': 1.0, 
                       'miserable': 0.9, 'upset': 0.6, 'discouraged': 0.7},
            'fear': {'afraid': 1.0, 'scared': 1.0, 'worried': 0.7, 'anxious': 0.8, 
                    'nervous': 0.6, 'concerned': 0.5, 'frightened': 0.9},
            'surprise': {'surprised': 1.0, 'shocked': 1.0, 'unexpected': 0.8, 'wow': 0.7, 'astonished': 0.9}
        }
        
        # Advanced linguistic patterns
        self.negation_words = ['not', 'no', 'never', 'neither', 'nobody', 'nothing', 'nowhere', 'hardly', 'barely']
        self.intensifiers = {'very': 1.3, 'extremely': 1.5, 'absolutely': 1.4, 'completely': 1.4, 
                           'totally': 1.3, 'really': 1.2, 'so': 1.1, 'too': 1.1}
        self.diminishers = {'slightly': 0.8, 'somewhat': 0.7, 'fairly': 0.8, 'rather': 0.9, 
                          'quite': 0.9, 'pretty': 0.8}
        
        # Initialize advanced features
        self.tfidf_vectorizer = TfidfVectorizer(max_features=5000, stop_words='english')
        self.lda_model = None
        self.kmeans_model = None
        self.feature_cache = {}
    
    @lru_cache(maxsize=1000)
    def _cached_sentiment(self, text_hash):
        """Cached sentiment analysis for repeated texts"""
        return self._compute_sentiment(text_hash)
    
    def _compute_sentiment(self, text):
        """Core sentiment computation"""
        tb_blob = TextBlob(text)
        tb_polarity = tb_blob.sentiment.polarity
        
        vader_scores = self.vader.polarity_scores(text)
        vader_compound = vader_scores['compound']
        
        # Weighted ensemble
        text_length = len(text.split())
        vader_weight = 0.6 if text_length < 10 else 0.5
        textblob_weight = 1 - vader_weight
        
        ensemble_score = (tb_polarity * textblob_weight + vader_compound * vader_weight)
        final_score = self._apply_linguistic_rules(text, ensemble_score)
        
        sentiment = 'Positive' if final_score > 0.1 else 'Negative' if final_score < -0.1 else 'Neutral'
        
        return {
            'sentiment': sentiment,
            'score': final_score,
            'confidence': abs(final_score),
            'subjectivity': tb_blob.sentiment.subjectivity,
            'textblob_score': tb_polarity,
            'vader_score': vader_compound
        }
    
    def _apply_linguistic_rules(self, text, base_score):
        """Enhanced linguistic rules with weighted modifiers"""
        words = text.lower().split()
        modified_score = base_score
        
        # Negation handling
        for i, word in enumerate(words):
            if word in self.negation_words and i < len(words) - 1:
                modified_score *= -0.5
        
        # Weighted intensifiers
        for word in words:
            if word in self.intensifiers:
                modified_score *= self.intensifiers[word]
        
        # Weighted diminishers
        for word in words:
            if word in self.diminishers:
                modified_score *= self.diminishers[word]
        
        # Punctuation effects
        exclamation_count = text.count('!')
        if exclamation_count > 0:
            modified_score *= (1 + 0.1 * min(exclamation_count, 3))
        
        return max(-1, min(1, modified_score))
    
    def detect_advanced_emotions(self, text):
        """Enhanced emotion detection with weighted scoring"""
        text_lower = text.lower()
        emotions = {}
        
        for emotion, keywords in self.emotion_keywords.items():
            score = 0
            for keyword, weight in keywords.items():
                if keyword in text_lower:
                    # Check for negation
                    pattern = r'\b(' + '|'.join(self.negation_words) + r')\s+\w*\s*' + keyword
                    if re.search(pattern, text_lower):
                        score -= weight * 0.5
                    else:
                        score += weight
            emotions[emotion] = max(0, score)
        
        return emotions
    
    def extract_advanced_features(self, texts):
        """Extract advanced NLP features for large datasets"""
        features = {}
        
        # TF-IDF features
        tfidf_matrix = self.tfidf_vectorizer.fit_transform(texts)
        features['tfidf'] = tfidf_matrix
        
        # Topic modeling
        if len(texts) > 10:
            n_topics = min(10, len(texts) // 5)
            self.lda_model = LatentDirichletAllocation(n_components=n_topics, random_state=42)
            topic_matrix = self.lda_model.fit_transform(tfidf_matrix)
            features['topics'] = topic_matrix
        
        # Text statistics
        features['text_stats'] = pd.DataFrame({
            'length': [len(text) for text in texts],
            'word_count': [len(text.split()) for text in texts],
            'sentence_count': [text.count('.') + text.count('!') + text.count('?') for text in texts],
            'exclamation_count': [text.count('!') for text in texts],
            'question_count': [text.count('?') for text in texts],
            'uppercase_ratio': [sum(1 for c in text if c.isupper()) / len(text) if text else 0 for text in texts]
        })
        
        return features
    
    def batch_analyze(self, texts, batch_size=100):
        """Batch processing for large datasets"""
        results = []
        
        # Process in batches
        for i in range(0, len(texts), batch_size):
            batch = texts[i:i+batch_size]
            
            # Parallel processing within batch
            with ThreadPoolExecutor(max_workers=self.n_workers) as executor:
                batch_results = list(executor.map(self._analyze_single, batch))
            
            results.extend(batch_results)
            
            # Progress indicator
            if i % (batch_size * 10) == 0:
                print(f"Processed {i + len(batch)}/{len(texts)} texts")
        
        return results
    
    def _analyze_single(self, text):
        """Analyze single text with caching"""
        text_hash = hashlib.md5(text.encode()).hexdigest()
        
        if text_hash in self.feature_cache:
            return self.feature_cache[text_hash]
        
        # Basic sentiment analysis
        sentiment_result = self._compute_sentiment(text)
        
        # Advanced emotion detection
        emotions = self.detect_advanced_emotions(text)
        
        # Combine results
        result = {
            **sentiment_result,
            'emotions': emotions,
            'text_length': len(text),
            'word_count': len(text.split()),
            'dominant_emotion': max(emotions, key=emotions.get) if any(emotions.values()) else 'None'
        }
        
        # Cache result
        if len(self.feature_cache) < self.cache_size:
            self.feature_cache[text_hash] = result
        
        return result
    
    def cluster_feedback(self, texts, n_clusters=5):
        """Cluster feedback for pattern analysis"""
        if len(texts) < n_clusters:
            return None
        
        # Extract TF-IDF features
        tfidf_matrix = self.tfidf_vectorizer.fit_transform(texts)
        
        # K-means clustering
        self.kmeans_model = KMeans(n_clusters=n_clusters, random_state=42)
        cluster_labels = self.kmeans_model.fit_predict(tfidf_matrix)
        
        # Get cluster centers and top terms
        feature_names = self.tfidf_vectorizer.get_feature_names_out()
        clusters = {}
        
        for i in range(n_clusters):
            cluster_center = self.kmeans_model.cluster_centers_[i]
            top_indices = cluster_center.argsort()[-10:][::-1]
            top_terms = [feature_names[idx] for idx in top_indices]
            
            clusters[f'cluster_{i}'] = {
                'top_terms': top_terms,
                'size': sum(1 for label in cluster_labels if label == i),
                'examples': [texts[j] for j, label in enumerate(cluster_labels) if label == i][:3]
            }
        
        return clusters
    
    def generate_insights(self, results):
        """Generate advanced insights from analysis results"""
        df = pd.DataFrame(results)
        
        insights = {
            'basic_stats': {
                'total_feedback': len(df),
                'sentiment_distribution': df['sentiment'].value_counts().to_dict(),
                'avg_confidence': df['confidence'].mean(),
                'avg_subjectivity': df['subjectivity'].mean()
            },
            'advanced_stats': {
                'text_length_stats': df['text_length'].describe().to_dict(),
                'word_count_stats': df['word_count'].describe().to_dict(),
                'confidence_by_sentiment': df.groupby('sentiment')['confidence'].mean().to_dict(),
                'subjectivity_by_sentiment': df.groupby('sentiment')['subjectivity'].mean().to_dict()
            },
            'emotion_analysis': {
                'dominant_emotions': df['dominant_emotion'].value_counts().to_dict(),
                'emotion_sentiment_correlation': {}
            },
            'quality_metrics': {
                'high_confidence_ratio': (df['confidence'] > 0.7).mean(),
                'neutral_ratio': (df['sentiment'] == 'Neutral').mean(),
                'mixed_emotion_ratio': (df.apply(lambda x: sum(x['emotions'].values()) > 1, axis=1)).mean()
            }
        }
        
        return insights
    
    def save_model(self, filepath):
        """Save trained models and cache"""
        model_data = {
            'tfidf_vectorizer': self.tfidf_vectorizer,
            'lda_model': self.lda_model,
            'kmeans_model': self.kmeans_model,
            'feature_cache': self.feature_cache
        }
        
        with open(filepath, 'wb') as f:
            pickle.dump(model_data, f)
    
    def load_model(self, filepath):
        """Load trained models and cache"""
        with open(filepath, 'rb') as f:
            model_data = pickle.load(f)
        
        self.tfidf_vectorizer = model_data['tfidf_vectorizer']
        self.lda_model = model_data['lda_model']
        self.kmeans_model = model_data['kmeans_model']
        self.feature_cache = model_data['feature_cache']