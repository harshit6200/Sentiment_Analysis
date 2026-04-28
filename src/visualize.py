import plotly.graph_objects as go
import plotly.express as px
from wordcloud import WordCloud
import pandas as pd
import base64
from io import BytesIO

class AdvancedVisualizer:
    def __init__(self):
        self.colors = {
            'Positive': '#2ecc71',
            'Negative': '#e74c3c',
            'Neutral': '#95a5a6'
        }
        # Fixed order - always show all 3 categories
        self.sentiment_order = ['Positive', 'Negative', 'Neutral']
    
    def _normalize_counts(self, sentiment_counts):
        """Always return all 3 sentiments in fixed order, even if count is 0"""
        normalized = {}
        for s in self.sentiment_order:
            # Handle case-insensitive keys
            count = 0
            for key, val in sentiment_counts.items():
                if key.strip().lower() == s.lower():
                    count = val
                    break
            normalized[s] = count
        # Remove sentiments with 0 count only for pie chart
        return normalized

    def create_sentiment_pie(self, sentiment_counts):
        counts = self._normalize_counts(sentiment_counts)
        # Only include non-zero values in pie
        labels = [s for s in self.sentiment_order if counts[s] > 0]
        values = [counts[s] for s in labels]
        colors = [self.colors[s] for s in labels]

        return {
            'data': [{
                'type': 'pie',
                'labels': labels,
                'values': values,
                'marker': {
                    'colors': colors,
                    'line': {'color': 'rgba(255,255,255,0.8)', 'width': 3}
                },
                'hole': 0.45,
                'textinfo': 'label+percent',
                'textfont': {'size': 16, 'color': 'white', 'family': 'Inter'},
                'hoverinfo': 'label+value+percent',
                'pull': [0.05] * len(labels)
            }],
            'layout': {
                'title': {
                    'text': '🎯 Sentiment Distribution',
                    'font': {'size': 22, 'color': 'white', 'family': 'Inter', 'weight': 700}
                },
                'height': 450,
                'showlegend': True,
                'legend': {
                    'font': {'color': 'white', 'size': 14},
                    'bgcolor': 'rgba(255,255,255,0.1)',
                    'bordercolor': 'rgba(255,255,255,0.3)',
                    'borderwidth': 2
                },
                'paper_bgcolor': 'rgba(0,0,0,0)',
                'plot_bgcolor': 'rgba(0,0,0,0)',
                'margin': {'t': 80, 'b': 40, 'l': 40, 'r': 40}
            }
        }
    
    def create_sentiment_bar(self, sentiment_counts):
        counts = self._normalize_counts(sentiment_counts)
        # Always show all 3 bars including 0 values
        labels = self.sentiment_order
        values = [counts[s] for s in labels]
        colors = [self.colors[s] for s in labels]

        return {
            'data': [{
                'type': 'bar',
                'x': labels,
                'y': values,
                'marker': {
                    'color': colors,
                    'line': {'color': 'rgba(255,255,255,0.8)', 'width': 2},
                    'opacity': 0.9
                },
                'text': values,
                'textposition': 'outside',
                'textfont': {'size': 16, 'color': 'white', 'weight': 700},
                'hovertemplate': '<b>%{x}</b><br>Count: %{y}<extra></extra>'
            }],
            'layout': {
                'title': {
                    'text': '📊 Sentiment Count Analysis',
                    'font': {'size': 22, 'color': 'white', 'family': 'Inter', 'weight': 700}
                },
                'xaxis': {
                    'title': {'text': 'Sentiment Category', 'font': {'color': 'white', 'size': 14}},
                    'tickfont': {'color': 'white', 'size': 13},
                    'gridcolor': 'rgba(255,255,255,0.1)',
                    'showgrid': False,
                    'categoryorder': 'array',
                    'categoryarray': labels
                },
                'yaxis': {
                    'title': {'text': 'Number of Responses', 'font': {'color': 'white', 'size': 14}},
                    'tickfont': {'color': 'white', 'size': 13},
                    'gridcolor': 'rgba(255,255,255,0.2)',
                    'showgrid': True
                },
                'height': 450,
                'paper_bgcolor': 'rgba(0,0,0,0)',
                'plot_bgcolor': 'rgba(0,0,0,0)',
                'margin': {'t': 80, 'b': 80, 'l': 80, 'r': 40}
            }
        }
    
    def create_confidence_distribution(self, df):
        fig = px.histogram(df, x='confidence', color='sentiment',
                          color_discrete_map=self.colors,
                          nbins=20,
                          title='Confidence Score Distribution')
        fig.update_layout(height=400, template='plotly_white')
        return fig.to_html(full_html=False, include_plotlyjs='cdn')
    
    def create_emotion_radar(self, emotion_totals):
        # Ensure we have valid data
        if not emotion_totals or all(v == 0 for v in emotion_totals.values()):
            # Return default data if no emotions detected
            emotion_totals = {'joy': 1, 'anger': 1, 'sadness': 1, 'fear': 1, 'surprise': 1}
        
        emotions = list(emotion_totals.keys())
        values = list(emotion_totals.values())
        
        # Capitalize emotion names for display
        emotions_display = [e.capitalize() for e in emotions]
        
        return {
            'data': [{
                'type': 'scatterpolar',
                'r': values,
                'theta': emotions_display,
                'fill': 'toself',
                'fillcolor': 'rgba(56, 189, 248, 0.3)',
                'line': {'color': '#38bdf8', 'width': 3},
                'marker': {'size': 10, 'color': '#38bdf8', 'symbol': 'circle'},
                'hovertemplate': '<b>%{theta}</b><br>Count: %{r}<extra></extra>'
            }],
            'layout': {
                'title': {
                    'text': '🎭 Emotion Intensity Radar',
                    'font': {'size': 22, 'color': 'white', 'family': 'Inter', 'weight': 700}
                },
                'polar': {
                    'radialaxis': {
                        'visible': True,
                        'range': [0, max(values) * 1.2] if values else [0, 10],
                        'gridcolor': 'rgba(255,255,255,0.3)',
                        'tickfont': {'color': 'white', 'size': 12}
                    },
                    'angularaxis': {
                        'gridcolor': 'rgba(255,255,255,0.3)',
                        'tickfont': {'color': 'white', 'size': 13, 'weight': 600}
                    },
                    'bgcolor': 'rgba(0,0,0,0)'
                },
                'height': 450,
                'paper_bgcolor': 'rgba(0,0,0,0)',
                'plot_bgcolor': 'rgba(0,0,0,0)',
                'margin': {'t': 80, 'b': 40, 'l': 40, 'r': 40}
            }
        }
    
    def create_wordcloud(self, text_data, sentiment_type='all'):
        wordcloud = WordCloud(width=800, height=400, 
                            background_color='white',
                            colormap='viridis',
                            max_words=100).generate(text_data)
        
        img = BytesIO()
        wordcloud.to_image().save(img, format='PNG')
        img.seek(0)
        img_base64 = base64.b64encode(img.getvalue()).decode()
        
        return f'<img src="data:image/png;base64,{img_base64}" style="width:100%; max-width:800px;">'
    
    def create_subjectivity_scatter(self, df):
        fig = px.scatter(df, x='confidence', y='subjectivity', 
                        color='sentiment',
                        color_discrete_map=self.colors,
                        title='Sentiment Confidence vs Subjectivity',
                        hover_data=['feedback'])
        fig.update_layout(height=400, template='plotly_white')
        return fig.to_html(full_html=False, include_plotlyjs='cdn')
    
    def create_top_keywords(self, keywords_dict, top_n=10):
        sorted_keywords = sorted(keywords_dict.items(), key=lambda x: x[1], reverse=True)[:top_n]
        words, counts = zip(*sorted_keywords) if sorted_keywords else ([], [])
        
        # Create gradient colors
        max_count = max(counts) if counts else 1
        colors = [f'rgba({int(102 + (231-102)*(c/max_count))}, {int(126 + (76-126)*(c/max_count))}, {int(234 + (60-234)*(c/max_count))}, 0.9)' for c in counts]
        
        return {
            'data': [{
                'type': 'bar',
                'x': list(counts),
                'y': list(words),
                'orientation': 'h',
                'marker': {
                    'color': colors,
                    'line': {'color': 'rgba(255,255,255,0.8)', 'width': 2}
                },
                'text': list(counts),
                'textposition': 'outside',
                'textfont': {'size': 14, 'color': 'white', 'weight': 600},
                'hovertemplate': '<b>%{y}</b><br>Frequency: %{x}<extra></extra>'
            }],
            'layout': {
                'title': {
                    'text': f'🔑 Top {top_n} Keywords',
                    'font': {'size': 22, 'color': 'white', 'family': 'Inter', 'weight': 700}
                },
                'xaxis': {
                    'title': {'text': 'Frequency', 'font': {'color': 'white', 'size': 14}},
                    'tickfont': {'color': 'white', 'size': 12},
                    'gridcolor': 'rgba(255,255,255,0.2)',
                    'showgrid': True
                },
                'yaxis': {
                    'title': {'text': 'Keywords', 'font': {'color': 'white', 'size': 14}},
                    'tickfont': {'color': 'white', 'size': 12},
                    'gridcolor': 'rgba(255,255,255,0.1)',
                    'showgrid': False
                },
                'height': 450,
                'paper_bgcolor': 'rgba(0,0,0,0)',
                'plot_bgcolor': 'rgba(0,0,0,0)',
                'margin': {'t': 80, 'b': 80, 'l': 120, 'r': 60}
            }
        }
