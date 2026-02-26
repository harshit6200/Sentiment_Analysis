import pandas as pd
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer

class AnalyticsEngine:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(max_features=50)
    
    def calculate_statistics(self, df):
        total = len(df)
        sentiment_counts = df['sentiment'].value_counts().to_dict()
        
        stats = {
            'total_feedback': total,
            'positive_count': sentiment_counts.get('Positive', 0),
            'negative_count': sentiment_counts.get('Negative', 0),
            'neutral_count': sentiment_counts.get('Neutral', 0),
            'positive_percentage': round((sentiment_counts.get('Positive', 0) / total) * 100, 2),
            'negative_percentage': round((sentiment_counts.get('Negative', 0) / total) * 100, 2),
            'neutral_percentage': round((sentiment_counts.get('Neutral', 0) / total) * 100, 2),
            'avg_confidence': round(df['confidence'].mean(), 3),
            'avg_subjectivity': round(df['subjectivity'].mean(), 3)
        }
        return stats
    
    def extract_keywords(self, texts):
        all_words = []
        for text in texts:
            words = text.split()
            all_words.extend(words)
        
        word_freq = Counter(all_words)
        return dict(word_freq.most_common(50))
    
    def get_sentiment_examples(self, df, sentiment, n=5):
        sentiment_df = df[df['sentiment'] == sentiment].nlargest(n, 'confidence')
        return sentiment_df[['feedback', 'confidence']].to_dict('records')
    
    def calculate_emotion_totals(self, df):
        emotion_totals = {
            'joy': 0, 'anger': 0, 'sadness': 0, 'fear': 0, 'surprise': 0
        }
        
        for emotions in df['emotions']:
            for emotion, count in emotions.items():
                emotion_totals[emotion] += count
        
        return emotion_totals
    
    def generate_insights(self, stats):
        insights = {
            'summary': self._generate_summary(stats),
            'strengths': self._identify_strengths(stats),
            'concerns': self._identify_concerns(stats),
            'recommendations': self._generate_recommendations(stats),
            'action_items': self._generate_action_items(stats)
        }
        return insights
    
    def _generate_summary(self, stats):
        total = stats['total_feedback']
        pos_pct = stats['positive_percentage']
        neg_pct = stats['negative_percentage']
        
        if pos_pct > 70:
            sentiment_level = "Excellent"
            description = f"The analysis of {total} feedback entries reveals an overwhelmingly positive response with {pos_pct}% positive sentiment. This indicates high satisfaction levels and effective delivery."
        elif pos_pct > 50:
            sentiment_level = "Good"
            description = f"Analysis of {total} responses shows a generally positive trend with {pos_pct}% positive feedback. While the overall sentiment is favorable, there's room for improvement."
        elif neg_pct > 50:
            sentiment_level = "Needs Improvement"
            description = f"The analysis of {total} feedback entries reveals concerning trends with {neg_pct}% negative sentiment. Immediate intervention is recommended to address underlying issues."
        else:
            sentiment_level = "Mixed"
            description = f"Analysis of {total} responses shows mixed sentiment with {pos_pct}% positive and {neg_pct}% negative feedback. A balanced approach is needed to address concerns while maintaining strengths."
        
        return {
            'level': sentiment_level,
            'description': description,
            'confidence': f"Prediction confidence: {stats['avg_confidence']*100:.1f}%",
            'subjectivity': f"Average subjectivity: {stats['avg_subjectivity']*100:.1f}% (Higher = more opinion-based)"
        }
    
    def _identify_strengths(self, stats):
        strengths = []
        
        if stats['positive_percentage'] > 40:
            strengths.append({
                'title': 'Strong Positive Response',
                'detail': f"{stats['positive_count']} students ({stats['positive_percentage']}%) expressed positive sentiment, indicating satisfaction with the current approach.",
                'impact': 'High'
            })
        
        if stats['avg_confidence'] > 0.5:
            strengths.append({
                'title': 'Clear Feedback Patterns',
                'detail': f"High confidence score ({stats['avg_confidence']:.2f}) indicates students are expressing clear, unambiguous opinions.",
                'impact': 'Medium'
            })
        
        if stats['neutral_percentage'] < 20:
            strengths.append({
                'title': 'Engaged Student Base',
                'detail': 'Low neutral responses suggest students are actively engaged and have formed strong opinions.',
                'impact': 'Medium'
            })
        
        if not strengths:
            strengths.append({
                'title': 'Opportunity for Growth',
                'detail': 'Current feedback provides valuable insights for improvement initiatives.',
                'impact': 'Medium'
            })
        
        return strengths
    
    def _identify_concerns(self, stats):
        concerns = []
        
        if stats['negative_percentage'] > 30:
            concerns.append({
                'title': 'High Negative Sentiment',
                'detail': f"{stats['negative_count']} students ({stats['negative_percentage']}%) expressed dissatisfaction. This requires immediate attention.",
                'severity': 'High',
                'priority': 1
            })
        elif stats['negative_percentage'] > 15:
            concerns.append({
                'title': 'Moderate Negative Feedback',
                'detail': f"{stats['negative_percentage']}% negative responses indicate areas needing improvement.",
                'severity': 'Medium',
                'priority': 2
            })
        
        if stats['neutral_percentage'] > 40:
            concerns.append({
                'title': 'High Neutral Response Rate',
                'detail': f"{stats['neutral_percentage']}% neutral feedback suggests students may be disengaged or feedback questions lack specificity.",
                'severity': 'Medium',
                'priority': 2
            })
        
        if stats['avg_confidence'] < 0.3:
            concerns.append({
                'title': 'Low Confidence Predictions',
                'detail': 'Ambiguous feedback patterns detected. Consider reviewing responses manually for nuanced insights.',
                'severity': 'Low',
                'priority': 3
            })
        
        if not concerns:
            concerns.append({
                'title': 'No Major Concerns',
                'detail': 'Feedback analysis shows no critical issues requiring immediate intervention.',
                'severity': 'Low',
                'priority': 4
            })
        
        return concerns
    
    def _generate_recommendations(self, stats):
        recommendations = []
        
        # Teaching Strategy Recommendations
        if stats['negative_percentage'] > 30:
            recommendations.append({
                'category': '🎯 Teaching Method Improvement',
                'recommendation': 'Implement interactive teaching techniques: Use case studies, group discussions, and hands-on activities to increase engagement',
                'expected_outcome': 'Improved student engagement and reduced negative sentiment',
                'timeline': '2-3 weeks',
                'strategy': 'Active Learning'
            })
            recommendations.append({
                'category': '📚 Content Delivery',
                'recommendation': 'Break complex topics into smaller, digestible modules with frequent check-ins for understanding',
                'expected_outcome': 'Better comprehension and reduced frustration',
                'timeline': 'Immediate',
                'strategy': 'Scaffolding Approach'
            })
            recommendations.append({
                'category': '💬 Communication Enhancement',
                'recommendation': 'Establish office hours and create multiple channels (email, discussion forum, chat) for student queries',
                'expected_outcome': 'Increased accessibility and student support',
                'timeline': '1 week',
                'strategy': 'Open Communication'
            })
        
        if stats['positive_percentage'] > 60:
            recommendations.append({
                'category': '✨ Best Practice Replication',
                'recommendation': 'Document successful teaching methods and share with department. Consider peer observation sessions',
                'expected_outcome': 'Sustained excellence and knowledge sharing',
                'timeline': 'Ongoing',
                'strategy': 'Continuous Excellence'
            })
            recommendations.append({
                'category': '🚀 Advanced Engagement',
                'recommendation': 'Introduce advanced topics, guest lectures, or industry connections to maintain high engagement',
                'expected_outcome': 'Enhanced learning experience and career readiness',
                'timeline': '1 month',
                'strategy': 'Enrichment'
            })
        
        if stats['neutral_percentage'] > 30:
            recommendations.append({
                'category': '🎨 Engagement Strategies',
                'recommendation': 'Use multimedia content (videos, simulations, real-world examples) to make content more relatable and interesting',
                'expected_outcome': 'Increased student interest and participation',
                'timeline': '2-4 weeks',
                'strategy': 'Multimodal Learning'
            })
            recommendations.append({
                'category': '🎮 Gamification',
                'recommendation': 'Introduce quizzes, competitions, or project-based learning to boost engagement',
                'expected_outcome': 'Higher motivation and active participation',
                'timeline': '3-4 weeks',
                'strategy': 'Game-Based Learning'
            })
        
        # Universal teaching strategies
        recommendations.append({
            'category': '📊 Feedback Loop',
            'recommendation': 'Implement weekly pulse checks or quick surveys to monitor sentiment trends in real-time',
            'expected_outcome': 'Early problem detection and agile response',
            'timeline': 'Ongoing',
            'strategy': 'Continuous Monitoring'
        })
        
        recommendations.append({
            'category': '🎓 Personalized Learning',
            'recommendation': 'Identify struggling students early and provide additional resources, tutoring, or modified assignments',
            'expected_outcome': 'Improved outcomes for at-risk students',
            'timeline': '2 weeks',
            'strategy': 'Differentiated Instruction'
        })
        
        recommendations.append({
            'category': '🤝 Peer Learning',
            'recommendation': 'Facilitate study groups, peer tutoring, or collaborative projects to build learning community',
            'expected_outcome': 'Enhanced understanding through peer teaching',
            'timeline': '2-3 weeks',
            'strategy': 'Collaborative Learning'
        })
        
        return recommendations
    
    def _generate_action_items(self, stats):
        actions = []
        
        if stats['negative_percentage'] > 25:
            actions.append({
                'priority': 'HIGH',
                'action': 'Review all negative feedback and categorize by theme',
                'owner': 'Course Coordinator',
                'deadline': 'Within 3 days'
            })
            actions.append({
                'priority': 'HIGH',
                'action': 'Schedule meeting with teaching team to discuss improvement strategies',
                'owner': 'Department Head',
                'deadline': 'Within 1 week'
            })
        
        if stats['positive_percentage'] > 50:
            actions.append({
                'priority': 'MEDIUM',
                'action': 'Identify and document best practices from positive feedback',
                'owner': 'Quality Assurance Team',
                'deadline': 'Within 2 weeks'
            })
        
        actions.append({
            'priority': 'MEDIUM',
            'action': 'Create detailed report with sentiment trends and share with stakeholders',
            'owner': 'Analytics Team',
            'deadline': 'Within 1 week'
        })
        
        actions.append({
            'priority': 'LOW',
            'action': 'Plan next feedback collection cycle with refined questions',
            'owner': 'Course Coordinator',
            'deadline': 'Within 1 month'
        })
        
        return actions
