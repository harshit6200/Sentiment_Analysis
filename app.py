from flask import Flask, render_template, request, jsonify, send_file
import pandas as pd
import os
from werkzeug.utils import secure_filename
from src.preprocess import AdvancedPreprocessor
from src.sentiment_analysis import AdvancedSentimentAnalyzer
from src.visualize import AdvancedVisualizer
from src.analytics import AnalyticsEngine
from datetime import datetime
import time
import threading

# Try to import advanced modules with fallback
try:
    from src.scalable_analyzer import ScalableSentimentAnalyzer
    from src.advanced_analytics import AdvancedAnalyticsEngine
    ADVANCED_FEATURES = True
    print("Advanced features loaded successfully")
except ImportError as e:
    print(f"Advanced features not available: {e}")
    ADVANCED_FEATURES = False
    ScalableSentimentAnalyzer = None
    AdvancedAnalyticsEngine = None

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
app.config['ALLOWED_EXTENSIONS'] = {'csv'}

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs('reports', exist_ok=True)

preprocessor = AdvancedPreprocessor()
analyzer = AdvancedSentimentAnalyzer()
visualizer = AdvancedVisualizer()
analytics = AnalyticsEngine()

# Initialize advanced components if available
if ADVANCED_FEATURES:
    try:
        scalable_analyzer = ScalableSentimentAnalyzer(cache_size=2000, n_workers=4)
        advanced_analytics = AdvancedAnalyticsEngine()
        print("Advanced analyzers initialized successfully")
    except Exception as e:
        print(f"Error initializing advanced analyzers: {e}")
        ADVANCED_FEATURES = False
        scalable_analyzer = None
        advanced_analytics = None
else:
    scalable_analyzer = None
    advanced_analytics = None

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        try:
            df = pd.read_csv(filepath)
            
            # Auto-detect feedback column
            feedback_col = None
            possible_names = ['feedback', 'comment', 'review', 'text', 'response', 'opinion', 'remarks']
            
            for col in df.columns:
                if col.lower() in possible_names:
                    feedback_col = col
                    break
            
            if feedback_col is None:
                for col in df.columns:
                    if df[col].dtype == 'object':
                        feedback_col = col
                        break
            
            if feedback_col is None:
                return jsonify({'error': 'No text column found in CSV'}), 400
            
            return jsonify({
                'success': True,
                'filename': filename,
                'rows': len(df),
                'columns': list(df.columns)
            })
        except Exception as e:
            return jsonify({'error': f'Error reading CSV: {str(e)}'}), 400
    
    return jsonify({'error': 'Invalid file type. Only CSV allowed'}), 400

@app.route('/analyze/<filename>')
def analyze(filename):
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    
    if not os.path.exists(filepath):
        return jsonify({'error': 'File not found'}), 404
    
    try:
        df = pd.read_csv(filepath)
        
        # Auto-detect feedback column
        feedback_col = None
        possible_names = ['feedback', 'comment', 'review', 'text', 'response', 'opinion', 'remarks']
        
        for col in df.columns:
            if col.lower() in possible_names:
                feedback_col = col
                break
        
        if feedback_col is None:
            # Use first text column with substantial content
            for col in df.columns:
                if df[col].dtype == 'object' and df[col].str.len().mean() > 10:
                    feedback_col = col
                    break
        
        if feedback_col is None:
            return jsonify({'error': 'No suitable feedback column found. Please ensure your CSV has a text column with feedback data.'}), 400
        
        results = []
        
        # Use scalable analyzer for large datasets if available
        if ADVANCED_FEATURES and scalable_analyzer and len(df) > 1000:
            print(f"Processing large dataset with {len(df)} rows using scalable analyzer")
            
            # Extract texts for batch processing
            texts = [str(row[feedback_col]) for _, row in df.iterrows() 
                    if str(row[feedback_col]).strip() and str(row[feedback_col]).lower() != 'nan']
            
            if not texts:
                return jsonify({'error': 'No valid feedback data found in the file'}), 400
            
            # Batch analysis with scalable analyzer
            batch_results = scalable_analyzer.batch_analyze(texts, batch_size=200)
            
            # Convert to expected format
            for i, result in enumerate(batch_results):
                if i < len(texts):
                    preprocessed = preprocessor.preprocess(texts[i])
                    results.append({
                        'original': texts[i],
                        'preprocessed': preprocessed,
                        'sentiment': result['sentiment'],
                        'confidence': result['confidence'],
                        'score': result['score'],
                        'emotions': result['emotions'],
                        'subjectivity': result['subjectivity']
                    })
        else:
            # Standard processing for smaller datasets
            for idx, row in df.iterrows():
                try:
                    feedback = str(row[feedback_col])
                    if not feedback or feedback.strip() == '' or feedback.lower() == 'nan':
                        continue
                        
                    preprocessed = preprocessor.preprocess(feedback)
                    if not preprocessed:
                        preprocessed = feedback.lower()
                        
                    analysis = analyzer.analyze_comprehensive(preprocessed)
                    
                    results.append({
                        'original': feedback,
                        'preprocessed': preprocessed,
                        'sentiment': analysis['sentiment'],
                        'confidence': analysis['confidence'],
                        'score': analysis['score'],
                        'emotions': analysis['emotions'],
                        'subjectivity': analysis['subjectivity']
                    })
                except Exception as e:
                    print(f"Error processing row {idx}: {e}")
                    continue
        
        if not results:
            return jsonify({'error': 'No valid feedback data found in the file'}), 400
        
        results_df = pd.DataFrame(results)
        results_df['feedback'] = results_df['original']
        
        # Normalize sentiment values to correct casing
        results_df['sentiment'] = results_df['sentiment'].str.strip().str.capitalize()
        results_df['sentiment'] = results_df['sentiment'].replace({
            'Positive': 'Positive', 'Negative': 'Negative', 'Neutral': 'Neutral',
            'POSITIVE': 'Positive', 'NEGATIVE': 'Negative', 'NEUTRAL': 'Neutral'
        })
        
        stats = analytics.calculate_statistics(results_df)
        sentiment_counts = results_df['sentiment'].value_counts().to_dict()
        emotion_totals = analytics.calculate_emotion_totals(results_df)
        keywords = analytics.extract_keywords(results_df['preprocessed'].tolist())
        detailed_insights = analytics.generate_insights(stats)
        
        all_text = ' '.join(results_df['preprocessed'].tolist())
        
        charts = {
            'pie': visualizer.create_sentiment_pie(sentiment_counts),
            'bar': visualizer.create_sentiment_bar(sentiment_counts),
            'emotions': visualizer.create_emotion_radar(emotion_totals),
            'keywords': visualizer.create_top_keywords(keywords)
        }
        
        examples = {
            'positive': analytics.get_sentiment_examples(results_df, 'Positive', 3),
            'negative': analytics.get_sentiment_examples(results_df, 'Negative', 3),
            'neutral': analytics.get_sentiment_examples(results_df, 'Neutral', 3)
        }
        
        results_df.to_csv(f'reports/analysis_{filename}', index=False)
        
        # Log to verify correct counts
        print(f"Total results: {len(results_df)}")
        print(f"Sentiment counts: {sentiment_counts}")
        print(f"Stats: {stats}")
        
        return jsonify({
            'success': True,
            'stats': stats,
            'charts': charts,
            'insights': detailed_insights,
            'examples': examples,
            'process_methodology': True
        })
    
    except Exception as e:
        print(f"Analysis error for {filename}: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'Analysis error: {str(e)}'}), 500

@app.route('/download/<filename>')
def download(filename):
    filepath = os.path.join('reports', f'analysis_{filename}')
    if os.path.exists(filepath):
        return send_file(filepath, as_attachment=True)
    return jsonify({'error': 'Report not found'}), 404

@app.route('/advanced_analysis/<filename>')
def advanced_analysis(filename):
    # Check if regular analysis results exist
    report_path = os.path.join('reports', f'analysis_{filename}')
    
    if os.path.exists(report_path):
        # Use already analyzed data
        try:
            results_df = pd.read_csv(report_path)
            
            # Calculate basic statistics
            sentiment_counts = results_df['sentiment'].value_counts().to_dict()
            avg_confidence = results_df['confidence'].mean()
            
            return jsonify({
                'success': True,
                'total_processed': len(results_df),
                'advanced_insights': {
                    'basic_stats': {
                        'total_feedback': len(results_df),
                        'sentiment_distribution': sentiment_counts,
                        'avg_confidence': avg_confidence
                    }
                },
                'clusters': {'message': 'Using standard analysis results'},
                'feature_summary': {
                    'total_features': len(results_df),
                    'avg_length': results_df['feedback'].str.len().mean() if 'feedback' in results_df.columns else 0
                }
            })
        except Exception as e:
            return jsonify({'error': f'Error reading analysis results: {str(e)}'}), 500
    
    # If no existing analysis, return error
    return jsonify({'error': 'Please run standard analysis first before advanced analysis'}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)