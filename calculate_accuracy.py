"""
Simple Accuracy Calculator

This script makes it easy to calculate the accuracy of your sentiment analysis system.
Just provide a CSV file with labeled feedback!
"""

import pandas as pd
from src.preprocess import AdvancedPreprocessor
from src.sentiment_analysis import AdvancedSentimentAnalyzer
from src.accuracy_evaluator import AccuracyEvaluator
import os

def calculate_accuracy_simple(csv_file='labeled_feedback.csv'):
    """
    Calculate accuracy from a labeled CSV file
    
    CSV Format Required:
    - Column 1: 'feedback' (the text)
    - Column 2: 'actual_sentiment' (Positive/Negative/Neutral)
    """
    
    print("\n" + "="*70)
    print("SENTIMENT ANALYSIS ACCURACY CALCULATOR")
    print("="*70)
    
    # Check if file exists
    if not os.path.exists(csv_file):
        print(f"\n❌ Error: File '{csv_file}' not found!")
        print("\nTo calculate accuracy, you need a CSV file with:")
        print("  - Column 'feedback': Student feedback text")
        print("  - Column 'actual_sentiment': Human-labeled sentiment")
        print("\nExample CSV format:")
        print("  feedback,actual_sentiment")
        print('  "Great professor!",Positive')
        print('  "Boring class",Negative')
        print('  "Average course",Neutral')
        print("\nCreate this file and run the script again!")
        return None
    
    # Load data
    print(f"\n📂 Loading labeled data from '{csv_file}'...")
    try:
        df = pd.read_csv(csv_file)
    except Exception as e:
        print(f"❌ Error reading CSV: {e}")
        return None
    
    # Validate columns
    if 'feedback' not in df.columns or 'actual_sentiment' not in df.columns:
        print("❌ Error: CSV must have 'feedback' and 'actual_sentiment' columns!")
        print(f"   Found columns: {list(df.columns)}")
        return None
    
    print(f"✓ Loaded {len(df)} labeled samples")
    
    # Initialize components
    print("\n🔧 Initializing sentiment analyzer...")
    preprocessor = AdvancedPreprocessor()
    analyzer = AdvancedSentimentAnalyzer()
    evaluator = AccuracyEvaluator()
    print("✓ Analyzer ready")
    
    # Run predictions
    print(f"\n🔍 Analyzing {len(df)} feedback samples...")
    predictions = []
    
    for idx, feedback in enumerate(df['feedback'], 1):
        if idx % 10 == 0:
            print(f"   Progress: {idx}/{len(df)}")
        
        preprocessed = preprocessor.preprocess(str(feedback))
        result = analyzer.analyze_comprehensive(preprocessed)
        predictions.append(result['sentiment'])
    
    print(f"✓ Completed {len(predictions)} predictions")
    
    # Calculate accuracy
    print("\n📊 Calculating accuracy metrics...")
    results = evaluator.calculate_accuracy(
        predictions=predictions,
        ground_truth=df['actual_sentiment'].tolist()
    )
    
    # Display results
    print("\n" + "="*70)
    evaluator.print_results()
    
    # Show some examples
    print("\n" + "="*70)
    print("SAMPLE PREDICTIONS (First 5):")
    print("="*70)
    
    df['predicted_sentiment'] = predictions
    for idx, row in df.head(5).iterrows():
        match = "✓" if row['predicted_sentiment'] == row['actual_sentiment'] else "✗"
        print(f"\n{match} Feedback: {row['feedback'][:60]}...")
        print(f"  Human Label: {row['actual_sentiment']}")
        print(f"  System Predicted: {row['predicted_sentiment']}")
    
    # Save results
    output_file = 'accuracy_test_results.csv'
    df.to_csv(output_file, index=False)
    print(f"\n✓ Full results saved to '{output_file}'")
    
    print("\n" + "="*70)
    print(f"FINAL ACCURACY: {results['accuracy']:.2f}%")
    print("="*70 + "\n")
    
    return results


def create_sample_labeled_data():
    """Create a sample labeled dataset for testing"""
    
    sample_data = {
        'feedback': [
            "The professor is excellent and explains concepts very clearly",
            "Terrible class, complete waste of my time",
            "The course is okay, nothing special",
            "I absolutely love this class! Best teacher ever!",
            "Boring lectures, very hard to follow",
            "Average teaching, could be better",
            "Amazing course content and delivery!",
            "I hate this class, worst experience",
            "It's fine, nothing to complain about",
            "Outstanding professor, learned so much!"
        ],
        'actual_sentiment': [
            'Positive', 'Negative', 'Neutral', 'Positive', 'Negative',
            'Neutral', 'Positive', 'Negative', 'Neutral', 'Positive'
        ]
    }
    
    df = pd.DataFrame(sample_data)
    df.to_csv('labeled_feedback.csv', index=False)
    print("✓ Created sample file 'labeled_feedback.csv' with 10 labeled samples")
    return 'labeled_feedback.csv'


if __name__ == "__main__":
    print("\n" + "="*70)
    print("WELCOME TO ACCURACY CALCULATOR")
    print("="*70)
    
    # Check if labeled data exists
    if not os.path.exists('labeled_feedback.csv'):
        print("\n📝 No labeled data found. Creating sample dataset...")
        create_sample_labeled_data()
        print("\n💡 TIP: Replace 'labeled_feedback.csv' with your own labeled data")
        print("   for more accurate results on your specific domain!")
    
    # Calculate accuracy
    results = calculate_accuracy_simple('labeled_feedback.csv')
    
    if results:
        print("\n✅ Accuracy calculation complete!")
        print("\nNext steps:")
        print("1. Create your own labeled dataset with real student feedback")
        print("2. Save it as 'labeled_feedback.csv'")
        print("3. Run this script again to get accurate results")
        print("\nOr specify a different file:")
        print("   python calculate_accuracy.py your_file.csv")
