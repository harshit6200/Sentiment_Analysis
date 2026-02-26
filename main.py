import pandas as pd
from src.preprocess import AdvancedPreprocessor
from src.sentiment_analysis import AdvancedSentimentAnalyzer

print("=" * 70)
print("🎓 Student Sentiment Analysis")
print("=" * 70)
print()

# Load data
data = pd.read_csv("data/feedback.csv")
print(f"📂 Loaded {len(data)} feedback entries\n")

# Initialize advanced components
preprocessor = AdvancedPreprocessor()
analyzer = AdvancedSentimentAnalyzer()

# Count sentiments
sentiment_count = {"Positive": 0, "Negative": 0, "Neutral": 0}

print("🔍 Analyzing feedback:\n")
print("-" * 70)

for idx, feedback in enumerate(data['feedback'], 1):
    # Preprocess and analyze
    cleaned = preprocessor.preprocess(feedback)
    analysis = analyzer.analyze_comprehensive(cleaned)
    sentiment = analysis['sentiment']
    confidence = analysis['confidence']
    
    sentiment_count[sentiment] += 1
    
    # Display results
    print(f"{idx}. {feedback}")
    print(f"   → {sentiment} (Confidence: {confidence:.2f})")
    print()

print("-" * 70)
print("\n📊 SUMMARY:")
print(f"   ✅ Positive: {sentiment_count['Positive']}")
print(f"   ❌ Negative: {sentiment_count['Negative']}")
print(f"   ➖ Neutral: {sentiment_count['Neutral']}")
print()
print("=" * 70)
print("💡 TIP: For advanced web interface with visualizations, run: python app.py")
print("=" * 70)
