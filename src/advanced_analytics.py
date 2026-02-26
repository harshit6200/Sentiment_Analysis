import pandas as pd
import numpy as np
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from scipy import stats
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import json

class AdvancedAnalyticsEngine:
    def __init__(self):
        self.scaler = StandardScaler()
        self.pca = PCA(n_components=0.95)  # Keep 95% of variance
        
    def comprehensive_analysis(self, results_df):
        """Perform comprehensive analysis on large datasets"""
        analysis = {
            'descriptive_stats': self._descriptive_statistics(results_df),
            'correlation_analysis': self._correlation_analysis(results_df),
            'outlier_detection': self._detect_outliers(results_df),
            'trend_analysis': self._trend_analysis(results_df),
            'segmentation': self._segment_analysis(results_df),
            'quality_assessment': self._quality_assessment(results_df)
        }
        
        return analysis
    
    def _descriptive_statistics(self, df):
        """Enhanced descriptive statistics"""
        numeric_cols = ['confidence', 'subjectivity', 'text_length', 'word_count']
        
        stats = {}
        for col in numeric_cols:
            if col in df.columns:
                stats[col] = {
                    'mean': df[col].mean(),
                    'median': df[col].median(),
                    'std': df[col].std(),
                    'min': df[col].min(),
                    'max': df[col].max(),
                    'q25': df[col].quantile(0.25),
                    'q75': df[col].quantile(0.75),
                    'skewness': df[col].skew(),
                    'kurtosis': df[col].kurtosis()
                }
        
        # Categorical statistics
        stats['sentiment_distribution'] = df['sentiment'].value_counts(normalize=True).to_dict()
        
        if 'dominant_emotion' in df.columns:
            stats['emotion_distribution'] = df['dominant_emotion'].value_counts(normalize=True).to_dict()
        
        return stats
    
    def _correlation_analysis(self, df):
        """Analyze correlations between features"""
        numeric_cols = ['confidence', 'subjectivity', 'text_length', 'word_count']
        available_cols = [col for col in numeric_cols if col in df.columns]
        
        if len(available_cols) < 2:
            return {}
        
        corr_matrix = df[available_cols].corr()
        
        # Find strong correlations
        strong_correlations = []
        for i in range(len(corr_matrix.columns)):
            for j in range(i+1, len(corr_matrix.columns)):
                corr_val = corr_matrix.iloc[i, j]
                if abs(corr_val) > 0.5:
                    strong_correlations.append({
                        'feature1': corr_matrix.columns[i],
                        'feature2': corr_matrix.columns[j],
                        'correlation': corr_val,
                        'strength': 'Strong' if abs(corr_val) > 0.7 else 'Moderate'
                    })
        
        return {
            'correlation_matrix': corr_matrix.to_dict(),
            'strong_correlations': strong_correlations
        }
    
    def _detect_outliers(self, df):
        """Detect outliers using multiple methods"""
        numeric_cols = ['confidence', 'subjectivity', 'text_length', 'word_count']
        available_cols = [col for col in numeric_cols if col in df.columns]
        
        outliers = {}
        
        for col in available_cols:
            # IQR method
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            
            iqr_outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)]
            
            # Z-score method
            z_scores = np.abs(stats.zscore(df[col]))
            z_outliers = df[z_scores > 3]
            
            outliers[col] = {
                'iqr_outliers': len(iqr_outliers),
                'z_score_outliers': len(z_outliers),
                'outlier_percentage': (len(iqr_outliers) / len(df)) * 100,
                'outlier_indices': iqr_outliers.index.tolist()[:10]  # First 10 outliers
            }
        
        return outliers
    
    def _trend_analysis(self, df):
        """Analyze trends in the data"""
        trends = {}
        
        # Sentiment trends by text length
        if 'text_length' in df.columns:
            df['length_category'] = pd.cut(df['text_length'], 
                                         bins=[0, 50, 150, 300, float('inf')], 
                                         labels=['Short', 'Medium', 'Long', 'Very Long'])
            
            sentiment_by_length = df.groupby('length_category')['sentiment'].value_counts(normalize=True).unstack(fill_value=0)
            trends['sentiment_by_length'] = sentiment_by_length.to_dict()
        
        # Confidence trends by sentiment
        confidence_by_sentiment = df.groupby('sentiment')['confidence'].agg(['mean', 'std', 'count']).to_dict()
        trends['confidence_by_sentiment'] = confidence_by_sentiment
        
        # Subjectivity patterns
        if 'subjectivity' in df.columns:
            df['subjectivity_category'] = pd.cut(df['subjectivity'], 
                                               bins=[0, 0.3, 0.7, 1.0], 
                                               labels=['Objective', 'Mixed', 'Subjective'])
            
            subjectivity_sentiment = df.groupby('subjectivity_category')['sentiment'].value_counts(normalize=True).unstack(fill_value=0)
            trends['sentiment_by_subjectivity'] = subjectivity_sentiment.to_dict()
        
        return trends
    
    def _segment_analysis(self, df):
        """Segment analysis for different user groups"""
        segments = {}
        
        # High confidence segments
        high_conf = df[df['confidence'] > 0.7]
        low_conf = df[df['confidence'] <= 0.3]
        
        segments['high_confidence'] = {
            'size': len(high_conf),
            'sentiment_distribution': high_conf['sentiment'].value_counts(normalize=True).to_dict(),
            'avg_subjectivity': high_conf['subjectivity'].mean() if 'subjectivity' in df.columns else None
        }
        
        segments['low_confidence'] = {
            'size': len(low_conf),
            'sentiment_distribution': low_conf['sentiment'].value_counts(normalize=True).to_dict(),
            'avg_subjectivity': low_conf['subjectivity'].mean() if 'subjectivity' in df.columns else None
        }
        
        # Length-based segments
        if 'text_length' in df.columns:
            short_texts = df[df['text_length'] < 50]
            long_texts = df[df['text_length'] > 200]
            
            segments['short_texts'] = {
                'size': len(short_texts),
                'avg_confidence': short_texts['confidence'].mean(),
                'sentiment_distribution': short_texts['sentiment'].value_counts(normalize=True).to_dict()
            }
            
            segments['long_texts'] = {
                'size': len(long_texts),
                'avg_confidence': long_texts['confidence'].mean(),
                'sentiment_distribution': long_texts['sentiment'].value_counts(normalize=True).to_dict()
            }
        
        return segments
    
    def _quality_assessment(self, df):
        """Assess data quality and analysis reliability"""
        quality = {}
        
        # Data completeness
        quality['completeness'] = {
            'total_records': len(df),
            'missing_values': df.isnull().sum().to_dict(),
            'completeness_ratio': (1 - df.isnull().sum() / len(df)).to_dict()
        }
        
        # Confidence distribution
        quality['confidence_assessment'] = {
            'high_confidence_ratio': (df['confidence'] > 0.7).mean(),
            'medium_confidence_ratio': ((df['confidence'] >= 0.3) & (df['confidence'] <= 0.7)).mean(),
            'low_confidence_ratio': (df['confidence'] < 0.3).mean(),
            'avg_confidence': df['confidence'].mean()
        }
        
        # Sentiment balance
        sentiment_counts = df['sentiment'].value_counts()
        total = len(df)
        quality['sentiment_balance'] = {
            'is_balanced': max(sentiment_counts) / total < 0.6,  # No class > 60%
            'dominant_class_ratio': max(sentiment_counts) / total,
            'minority_class_ratio': min(sentiment_counts) / total
        }
        
        # Text quality indicators
        if 'text_length' in df.columns:
            quality['text_quality'] = {
                'avg_length': df['text_length'].mean(),
                'very_short_texts': (df['text_length'] < 10).sum(),
                'very_long_texts': (df['text_length'] > 500).sum(),
                'length_variance': df['text_length'].var()
            }
        
        return quality
    
    def generate_advanced_visualizations(self, df, analysis_results):
        """Generate advanced visualizations for large datasets"""
        charts = {}
        
        # Correlation heatmap
        if 'correlation_analysis' in analysis_results:
            corr_data = analysis_results['correlation_analysis']['correlation_matrix']
            if corr_data:
                corr_df = pd.DataFrame(corr_data)
                
                fig = go.Figure(data=go.Heatmap(
                    z=corr_df.values,
                    x=corr_df.columns,
                    y=corr_df.columns,
                    colorscale='RdBu',
                    zmid=0
                ))
                fig.update_layout(title='Feature Correlation Matrix')
                charts['correlation_heatmap'] = fig.to_json()
        
        # Distribution plots
        if 'confidence' in df.columns:
            fig = px.histogram(df, x='confidence', color='sentiment', 
                             title='Confidence Distribution by Sentiment')
            charts['confidence_distribution'] = fig.to_json()
        
        # Scatter plot matrix
        numeric_cols = ['confidence', 'subjectivity', 'text_length', 'word_count']
        available_cols = [col for col in numeric_cols if col in df.columns]
        
        if len(available_cols) >= 2:
            fig = px.scatter_matrix(df, dimensions=available_cols, 
                                  color='sentiment', title='Feature Relationships')
            charts['scatter_matrix'] = fig.to_json()
        
        # Box plots for outlier visualization
        if 'confidence' in df.columns:
            fig = px.box(df, x='sentiment', y='confidence', 
                        title='Confidence Distribution by Sentiment')
            charts['confidence_boxplot'] = fig.to_json()
        
        return charts
    
    def export_analysis_report(self, analysis_results, filepath):
        """Export comprehensive analysis report"""
        report = {
            'timestamp': datetime.now().isoformat(),
            'analysis_type': 'Advanced Sentiment Analysis',
            'results': analysis_results
        }
        
        with open(filepath, 'w') as f:
            json.dump(report, f, indent=2, default=str)
        
        return filepath