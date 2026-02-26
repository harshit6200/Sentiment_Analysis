"""
Test Accuracy on Custom Dataset

This script tests the sentiment analyzer on your specific CSV file.
"""

import pandas as pd
from src.preprocess import AdvancedPreprocessor
from src.sentiment_analysis import AdvancedSentimentAnalyzer
from src.accuracy_evaluator import AccuracyEvaluator
import os

def test_on_custom_file(csv_path):
    """Test accuracy on custom CSV file"""
    
    print("\n" + "="*70)
    print("TESTING SENTIMENT ANALYZER ON CUSTOM DATASET")
    print("="*70)
    
    # Check if file exists
    if not os.path.exists(csv_path):
        print(f"\n❌ Error: File not found: {csv_path}")
        return None
    
    # Load data
    print(f"\n📂 Loading data from: {csv_path}")
    try:
        df = pd.read_csv(csv_path)
        print(f"✓ Loaded {len(df)} rows")
        print(f"✓ Columns: {list(df.columns)}")
    except Exception as e:
        print(f"❌ Error reading CSV: {e}")
        return None
    
    # Detect columns
    print("\n🔍 Detecting columns...")
    
    # Find feedback column
    feedback_col = None
    possible_feedback_names = ['feedback', 'comment', 'review', 'text', 'response', 'opinion', 'remarks', 'message']
    for col in df.columns:
        if col.lower() in possible_feedback_names:
            feedback_col = col
            break
    
    if feedback_col is None:
        # Use first text column
        for col in df.columns:
            if df[col].dtype == 'object':
                feedback_col = col
                break
    
    # Find sentiment column
    sentiment_col = None
    possible_sentiment_names = ['sentiment', 'label', 'actual_sentiment', 'ground_truth', 'class', 'category']
    for col in df.columns:
        if col.lower() in possible_sentiment_names:
            sentiment_col = col
            break
    
    if feedback_col is None:
        print("❌ Error: Could not find feedback column")
        print(f"   Available columns: {list(df.columns)}")
        return None
    
    if sentiment_col is None:
        print("❌ Error: Could not find sentiment/label column")
        print(f"   Available columns: {list(df.columns)}")
        print("\n💡 Your CSV needs a column with ground truth labels (Positive/Negative/Neutral)")
        return None
    
    print(f"✓ Feedback column: {feedback_col}")
    print(f"✓ Sentiment column: {sentiment_col}")
    
    # Clean data
    print("\n🧹 Cleaning data...")
    df = df[[feedback_col, sentiment_col]].dropna()
    df = df[df[feedback_col].str.strip() != '']
    print(f"✓ {len(df)} valid samples after cleaning")
    
    if len(df) == 0:
        print("❌ Error: No valid data found")
        return None
    
    # Standardize sentiment labels
    print("\n🔄 Standardizing sentiment labels...")
    label_mapping = {
        'positive': 'Positive', 'pos': 'Positive', '1': 'Positive', 1: 'Positive',
        'negative': 'Negative', 'neg': 'Negative', '0': 'Negative', 0: 'Negative',
        'neutral': 'Neutral', 'neu': 'Neutral', '2': 'Neutral', 2: 'Neutral'
    }
    
    df[sentiment_col] = df[sentiment_col].astype(str).str.lower().str.strip()
    df[sentiment_col] = df[sentiment_col].map(label_mapping)
    
    # Remove unmapped labels
    df = df[df[sentiment_col].notna()]
    print(f"✓ {len(df)} samples with valid labels")
    
    if len(df) == 0:
        print("❌ Error: No valid sentiment labels found")
        print("   Labels should be: Positive/Negative/Neutral (or 1/0/2)")
        return None
    
    # Show label distribution
    print("\n📊 Label distribution:")
    for sentiment, count in df[sentiment_col].value_counts().items():
        percentage = (count / len(df)) * 100
        print(f"   {sentiment}: {count} ({percentage:.1f}%)")
    
    # Initialize components
    print("\n🔧 Initializing sentiment analyzer...")
    preprocessor = AdvancedPreprocessor()
    analyzer = AdvancedSentimentAnalyzer()
    evaluator = AccuracyEvaluator()
    
    # Run predictions
    print(f"\n🔍 Analyzing {len(df)} feedback samples...")
    predictions = []
    
    for idx, feedback in enumerate(df[feedback_col], 1):
        if idx % 100 == 0:
            print(f"   Progress: {idx}/{len(df)}")
        
        try:
            preprocessed = preprocessor.preprocess(str(feedback))
            result = analyzer.analyze_comprehensive(preprocessed)
            predictions.append(result['sentiment'])
        except Exception as e:
            print(f"   Warning: Error on row {idx}: {e}")
            predictions.append('Neutral')  # Default
    
    print(f"✓ Completed {len(predictions)} predictions")
    
    # Calculate accuracy
    print("\n📊 Calculating accuracy metrics...")
    results = evaluator.calculate_accuracy(
        predictions=predictions,
        ground_truth=df[sentiment_col].tolist()
    )
    
    # Display results
    evaluator.print_results()
    
    # Show sample predictions
    print("\n" + "="*70)
    print("SAMPLE PREDICTIONS (First 10):")
    print("="*70)
    
    df['predicted_sentiment'] = predictions
    for idx, row in df.head(10).iterrows():
        match = "✓" if row['predicted_sentiment'] == row[sentiment_col] else "✗"
        print(f"\n{match} Feedback: {str(row[feedback_col])[:60]}...")
        print(f"  Actual: {row[sentiment_col]}")
        print(f"  Predicted: {row['predicted_sentiment']}")
    
    # Save results
    output_file = 'custom_dataset_results.csv'
    df.to_csv(output_file, index=False)
    print(f"\n✓ Full results saved to '{output_file}'")
    
    print("\n" + "="*70)
    print(f"FINAL ACCURACY: {results['accuracy']:.2f}%")
    print("="*70 + "\n")
    
    return results


if __name__ == "__main__":
    # Test on the specified file
    csv_path = r"C:\Users\Harshit\Downloads\finalDataset0.2.csv"
    
    results = test_on_custom_file(csv_path)
    
    if results:
        accuracy = results['accuracy']
        
        print("\n📈 ANALYSIS:")
        if accuracy >= 90:
            print(f"✅ Excellent! Accuracy: {accuracy:.2f}%")
        elif accuracy >= 80:
            print(f"✅ Good! Accuracy: {accuracy:.2f}%")
        elif accuracy >= 70:
            print(f"⚠️  Fair. Accuracy: {accuracy:.2f}%")
        else:
            print(f"❌ Needs improvement. Accuracy: {accuracy:.2f}%")
        
        print("\n💡 RECOMMENDATIONS:")
        if accuracy < 90:
            print("To improve accuracy:")
            print("  1. Use the improved analyzer: src/sentiment_analysis_improved.py")
            print("  2. Add more domain-specific keywords")
            print("  3. Fine-tune thresholds based on confusion matrix")
            print("  4. Check if labels are correct in your dataset")
