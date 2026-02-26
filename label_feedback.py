"""
Interactive Feedback Labeling Tool

This tool helps you label feedback interactively.
"""

import pandas as pd
import os

def interactive_labeling(input_file='feedback_analysis_results.csv',
                        output_file='labeled_feedback.csv',
                        sample_size=50):
    """Interactive labeling tool"""
    
    print("\n" + "="*70)
    print("INTERACTIVE FEEDBACK LABELING TOOL")
    print("="*70)
    
    # Load data
    print(f"\n📂 Loading data from: {input_file}")
    try:
        df = pd.read_csv(input_file)
        print(f"✓ Loaded {len(df)} feedback entries")
    except Exception as e:
        print(f"❌ Error: {e}")
        return None
    
    # Check if already labeled
    if os.path.exists(output_file):
        print(f"\n⚠️  Found existing labeled file: {output_file}")
        response = input("Continue labeling? (y/n): ").lower()
        if response != 'y':
            print("Exiting...")
            return None
        
        # Load existing labels
        labeled_df = pd.read_csv(output_file)
        print(f"✓ Loaded {len(labeled_df)} existing labels")
    else:
        labeled_df = pd.DataFrame(columns=['feedback', 'actual_sentiment'])
    
    # Sample data
    sample_df = df.sample(n=min(sample_size, len(df)), random_state=42)
    
    # Instructions
    print("\n" + "="*70)
    print("INSTRUCTIONS:")
    print("="*70)
    print("For each feedback, enter:")
    print("  p = Positive")
    print("  n = Negative")
    print("  u = Neutral (neUtral)")
    print("  s = Skip")
    print("  q = Quit and save")
    print("="*70 + "\n")
    
    labeled_count = 0
    
    # Label each feedback
    for idx, row in sample_df.iterrows():
        # Skip if already labeled
        if row['feedback'] in labeled_df['feedback'].values:
            continue
        
        print("\n" + "-"*70)
        print(f"Feedback #{labeled_count + 1}:")
        print("-"*70)
        print(f"{row['feedback']}")
        print("-"*70)
        
        while True:
            label = input("Label (p/n/u/s/q): ").lower().strip()
            
            if label == 'q':
                print("\n💾 Saving and quitting...")
                break
            elif label == 's':
                print("⏭️  Skipped")
                break
            elif label == 'p':
                sentiment = 'Positive'
                break
            elif label == 'n':
                sentiment = 'Negative'
                break
            elif label == 'u':
                sentiment = 'Neutral'
                break
            else:
                print("❌ Invalid input. Use p/n/u/s/q")
        
        if label == 'q':
            break
        elif label != 's':
            # Add to labeled data
            new_row = pd.DataFrame({
                'feedback': [row['feedback']],
                'actual_sentiment': [sentiment]
            })
            labeled_df = pd.concat([labeled_df, new_row], ignore_index=True)
            labeled_count += 1
            print(f"✓ Labeled as {sentiment}")
            
            # Save periodically
            if labeled_count % 10 == 0:
                labeled_df.to_csv(output_file, index=False)
                print(f"\n💾 Auto-saved {labeled_count} labels")
    
    # Final save
    if len(labeled_df) > 0:
        labeled_df.to_csv(output_file, index=False)
        print("\n" + "="*70)
        print("LABELING COMPLETE")
        print("="*70)
        print(f"✅ Labeled {len(labeled_df)} feedback entries")
        print(f"✅ Saved to: {output_file}")
        
        # Show distribution
        print("\n📊 Label Distribution:")
        for sentiment, count in labeled_df['actual_sentiment'].value_counts().items():
            print(f"   {sentiment}: {count}")
        
        print("\n" + "="*70)
        print("NEXT STEP:")
        print("="*70)
        print("Run: python test_accuracy.py")
        print("="*70 + "\n")
    else:
        print("\n⚠️  No labels created")
    
    return labeled_df


if __name__ == "__main__":
    interactive_labeling(sample_size=50)
