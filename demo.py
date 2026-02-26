import pandas as pd
from src.preprocess import AdvancedPreprocessor
from src.sentiment_analysis import AdvancedSentimentAnalyzer
from src.analytics import AnalyticsEngine

def run_demo():
    print("=" * 70)
    print("🎓 Advanced Student Sentiment Analysis - Demo")
    print("=" * 70)
    print()
    
    # Load data
    print("📂 Loading feedback data...")
    df = pd.read_csv("data/feedback.csv")
    print(f"✅ Loaded {len(df)} feedback entries\n")
    
    # Initialize components
    preprocessor = AdvancedPreprocessor()
    analyzer = AdvancedSentimentAnalyzer()
    analytics = AnalyticsEngine()
    
    # Analyze feedback
    print("🔍 Analyzing feedback...\n")
    results = []
    
    for idx, row in df.iterrows():
        feedback = str(row['feedback'])
        preprocessed = preprocessor.preprocess(feedback)
        analysis = analyzer.analyze_comprehensive(preprocessed)
        
        results.append({
            'feedback': feedback,
            'sentiment': analysis['sentiment'],
            'confidence': analysis['confidence'],
            'score': analysis['score'],
            'emotions': analysis['emotions'],
            'subjectivity': analysis['subjectivity']
        })
        
        # Show first 5 examples
        if idx < 5:
            print(f"📝 Feedback: {feedback[:60]}...")
            print(f"   Sentiment: {analysis['sentiment']} (Confidence: {analysis['confidence']:.2f})")
            print(f"   Emotions: {analysis['emotions']}")
            print()
    
    # Create results dataframe
    results_df = pd.DataFrame(results)
    
    # Calculate statistics
    stats = analytics.calculate_statistics(results_df)
    
    print("=" * 70)
    print("📊 ANALYSIS RESULTS")
    print("=" * 70)
    print()
    print(f"Total Feedback: {stats['total_feedback']}")
    print()
    print(f"✅ Positive: {stats['positive_count']} ({stats['positive_percentage']}%)")
    print(f"❌ Negative: {stats['negative_count']} ({stats['negative_percentage']}%)")
    print(f"➖ Neutral: {stats['neutral_count']} ({stats['neutral_percentage']}%)")
    print()
    print(f"Average Confidence: {stats['avg_confidence']:.3f}")
    print(f"Average Subjectivity: {stats['avg_subjectivity']:.3f}")
    print()
    
    # Generate insights
    insights = analytics.generate_insights(stats)
    print("💡 KEY INSIGHTS:")
    for insight in insights:
        print(f"   {insight}")
    print()
    
    # Save results
    results_df.to_csv('reports/demo_analysis.csv', index=False)
    print("💾 Results saved to: reports/demo_analysis.csv")
    print()
    print("=" * 70)
    print("🌐 For interactive web interface, run: python app.py")
    print("=" * 70)

if __name__ == "__main__":
    run_demo()
