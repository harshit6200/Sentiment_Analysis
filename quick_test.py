"""Quick test to verify improvements"""

from src.preprocess import AdvancedPreprocessor
from src.sentiment_analysis_improved import ImprovedSentimentAnalyzer

# Test cases that were failing
test_cases = [
    ("The course is okay, could be better.", "Neutral"),
    ("It's fine, nothing to complain about.", "Neutral"),
]

preprocessor = AdvancedPreprocessor()
analyzer = ImprovedSentimentAnalyzer()

print("\n" + "="*70)
print("TESTING IMPROVED ANALYZER ON PROBLEM CASES")
print("="*70)

for text, expected in test_cases:
    preprocessed = preprocessor.preprocess(text)
    result = analyzer.analyze_comprehensive(preprocessed)
    
    match = "✓" if result['sentiment'] == expected else "✗"
    print(f"\n{match} Text: {text}")
    print(f"  Expected: {expected}")
    print(f"  Got: {result['sentiment']}")
    print(f"  Score: {result['score']:.3f}")
    print(f"  Preprocessed: {preprocessed}")

print("\n" + "="*70)
print("Run: python compare_accuracy.py")
print("="*70 + "\n")
