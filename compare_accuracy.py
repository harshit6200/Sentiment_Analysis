"""
Compare Old vs Improved Sentiment Analyzer

This script compares the accuracy of the original analyzer
vs the improved analyzer to show the improvement.
"""

import pandas as pd
from src.preprocess import AdvancedPreprocessor
from src.sentiment_analysis import AdvancedSentimentAnalyzer
from src.sentiment_analysis_improved import ImprovedSentimentAnalyzer
from src.accuracy_evaluator import AccuracyEvaluator

def create_test_data():
    """Create test dataset with ground truth labels"""
    test_data = {
        'feedback': [
            "The professor explains concepts very clearly and makes learning enjoyable.",
            "Terrible experience. The lectures are boring and hard to follow.",
            "Average class. Nothing special but gets the job done.",
            "I absolutely love this course! Best teacher ever!",
            "Worst class I've ever taken. Complete waste of time.",
            "The course is okay, could be better.",
            "Amazing teaching methods and very helpful professor.",
            "I hate this class. The professor is always late.",
            "It's fine, nothing to complain about.",
            "Excellent course content and delivery!",
            "Not good at all, very disappointing.",
            "The professor is engaging and knowledgeable.",
            "Boring lectures, hard to stay awake.",
            "Decent course, meets expectations.",
            "Outstanding professor, learned so much!",
            "Confusing explanations, unclear expectations.",
            "The class is alright, nothing extraordinary.",
            "Fantastic course! Highly recommend!",
            "Waste of money, terrible teaching.",
            "Average teaching, could use improvement."
        ],
        'actual_sentiment': [
            'Positive', 'Negative', 'Neutral', 'Positive', 'Negative',
            'Neutral', 'Positive', 'Negative', 'Neutral', 'Positive',
            'Negative', 'Positive', 'Negative', 'Neutral', 'Positive',
            'Negative', 'Neutral', 'Positive', 'Negative', 'Neutral'
        ]
    }
    return pd.DataFrame(test_data)

def test_analyzer(analyzer, df, preprocessor, name="Analyzer"):
    """Test an analyzer and return accuracy"""
    predictions = []
    
    for feedback in df['feedback']:
        preprocessed = preprocessor.preprocess(feedback)
        result = analyzer.analyze_comprehensive(preprocessed)
        predictions.append(result['sentiment'])
    
    evaluator = AccuracyEvaluator()
    results = evaluator.calculate_accuracy(
        predictions=predictions,
        ground_truth=df['actual_sentiment'].tolist()
    )
    
    return results, predictions

def main():
    print("\n" + "="*70)
    print("ACCURACY COMPARISON: OLD vs IMPROVED ANALYZER")
    print("="*70)
    
    # Create test data
    print("\n📊 Creating test dataset...")
    df = create_test_data()
    print(f"✓ Created {len(df)} labeled samples")
    
    # Initialize components
    preprocessor = AdvancedPreprocessor()
    old_analyzer = AdvancedSentimentAnalyzer()
    new_analyzer = ImprovedSentimentAnalyzer()
    
    # Test old analyzer
    print("\n🔍 Testing ORIGINAL analyzer...")
    old_results, old_predictions = test_analyzer(old_analyzer, df, preprocessor, "Original")
    old_accuracy = old_results['accuracy']
    
    # Test improved analyzer
    print("🔍 Testing IMPROVED analyzer...")
    new_results, new_predictions = test_analyzer(new_analyzer, df, preprocessor, "Improved")
    new_accuracy = new_results['accuracy']
    
    # Display comparison
    print("\n" + "="*70)
    print("RESULTS COMPARISON")
    print("="*70)
    
    print(f"\n📊 ORIGINAL Analyzer:")
    print(f"   Accuracy: {old_accuracy:.2f}%")
    print(f"   Correct: {old_results['correct_predictions']}/{old_results['total_predictions']}")
    
    print(f"\n📊 IMPROVED Analyzer:")
    print(f"   Accuracy: {new_accuracy:.2f}%")
    print(f"   Correct: {new_results['correct_predictions']}/{new_results['total_predictions']}")
    
    improvement = new_accuracy - old_accuracy
    print(f"\n✨ IMPROVEMENT: {improvement:+.2f}%")
    
    if improvement > 0:
        print(f"   🎉 Success! Accuracy improved by {improvement:.2f}%")
    elif improvement == 0:
        print(f"   ⚠️  No change in accuracy")
    else:
        print(f"   ⚠️  Accuracy decreased by {abs(improvement):.2f}%")
    
    # Show detailed comparison
    print("\n" + "="*70)
    print("DETAILED COMPARISON (First 10 samples)")
    print("="*70)
    
    df['old_prediction'] = old_predictions
    df['new_prediction'] = new_predictions
    
    for idx, row in df.head(10).iterrows():
        actual = row['actual_sentiment']
        old_pred = row['old_prediction']
        new_pred = row['new_prediction']
        
        old_match = "✓" if old_pred == actual else "✗"
        new_match = "✓" if new_pred == actual else "✗"
        
        print(f"\n{idx+1}. {row['feedback'][:50]}...")
        print(f"   Actual: {actual}")
        print(f"   Old: {old_pred} {old_match}  |  New: {new_pred} {new_match}")
        
        if old_pred != new_pred:
            if new_pred == actual:
                print(f"   💚 FIXED! Changed from {old_pred} to {new_pred}")
            else:
                print(f"   ⚠️  Changed from {old_pred} to {new_pred}")
    
    # Save results
    df.to_csv('accuracy_comparison_results.csv', index=False)
    print(f"\n✓ Full results saved to 'accuracy_comparison_results.csv'")
    
    print("\n" + "="*70)
    if new_accuracy >= 90:
        print(f"🎯 TARGET ACHIEVED! Accuracy: {new_accuracy:.2f}% (Goal: 90%+)")
    else:
        needed = 90 - new_accuracy
        print(f"📈 Progress: {new_accuracy:.2f}% (Need {needed:.2f}% more to reach 90%)")
    print("="*70 + "\n")
    
    return old_accuracy, new_accuracy

if __name__ == "__main__":
    old_acc, new_acc = main()
    
    print("\n💡 NEXT STEPS:")
    if new_acc >= 90:
        print("✅ Accuracy goal achieved!")
        print("✅ Replace old analyzer with improved version in app.py")
    else:
        print("📝 Further improvements needed:")
        print("   1. Add more domain-specific keywords")
        print("   2. Fine-tune classification thresholds")
        print("   3. Improve neutral detection")
        print("   4. Test with larger labeled dataset")
