"""
Test Accuracy Evaluation Script

This script demonstrates how to evaluate the accuracy of the sentiment analysis system
using a labeled test dataset.

Usage:
    python test_accuracy.py
"""

import pandas as pd
from src.preprocess import AdvancedPreprocessor
from src.sentiment_analysis import AdvancedSentimentAnalyzer
from src.accuracy_evaluator import AccuracyEvaluator

def create_sample_test_data():
    """Create a sample test dataset with ground truth labels"""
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
            "Excellent course content and delivery!"
        ],
        'actual_sentiment': [
            'Positive', 'Negative', 'Neutral', 'Positive', 'Negative',
            'Neutral', 'Positive', 'Negative', 'Neutral', 'Positive'
        ]
    }
    return pd.DataFrame(test_data)

def run_accuracy_test():
    """Run accuracy evaluation on test dataset"""
    
    print("="*70)
    print("SENTIMENT ANALYSIS ACCURACY TESTING")
    print("="*70)
    
    # Initialize components
    preprocessor = AdvancedPreprocessor()
    analyzer = AdvancedSentimentAnalyzer()
    evaluator = AccuracyEvaluator()
    
    # Create test dataset
    print("\n1. Creating test dataset with ground truth labels...")
    test_df = create_sample_test_data()
    print(f"   ✓ Created {len(test_df)} test samples")
    
    # Run predictions
    print("\n2. Running sentiment analysis predictions...")
    predictions = []
    for feedback in test_df['feedback']:
        preprocessed = preprocessor.preprocess(feedback)
        result = analyzer.analyze_comprehensive(preprocessed)
        predictions.append(result['sentiment'])
    
    test_df['predicted_sentiment'] = predictions
    print(f"   ✓ Completed {len(predictions)} predictions")
    
    # Calculate accuracy
    print("\n3. Calculating accuracy metrics...")
    results = evaluator.calculate_accuracy(
        predictions=test_df['predicted_sentiment'].tolist(),
        ground_truth=test_df['actual_sentiment'].tolist()
    )
    
    # Display results
    evaluator.print_results()
    
    # Show sample predictions
    print("\nSAMPLE PREDICTIONS:")
    print("-"*70)
    for idx, row in test_df.head(5).iterrows():
        match = "✓" if row['predicted_sentiment'] == row['actual_sentiment'] else "✗"
        print(f"{match} Feedback: {row['feedback'][:50]}...")
        print(f"  Actual: {row['actual_sentiment']}, Predicted: {row['predicted_sentiment']}\n")
    
    # Save results
    test_df.to_csv('test_results.csv', index=False)
    print("✓ Test results saved to 'test_results.csv'")
    
    return results

if __name__ == "__main__":
    results = run_accuracy_test()
    
    print("\n" + "="*70)
    print(f"FINAL ACCURACY: {results['accuracy']:.2f}%")
    print("="*70)
