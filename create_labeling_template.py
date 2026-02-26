"""
Create Labeling Template

This script creates a template CSV file with random samples
for you to manually label.
"""

import pandas as pd
import random

def create_labeling_template(input_file='feedback_analysis_results.csv', 
                            output_file='feedback_to_label.csv',
                            sample_size=50):
    """Create a template for manual labeling"""
    
    print("\n" + "="*70)
    print("CREATING LABELING TEMPLATE")
    print("="*70)
    
    # Load analyzed results
    print(f"\n📂 Loading data from: {input_file}")
    try:
        df = pd.read_csv(input_file)
        print(f"✓ Loaded {len(df)} feedback entries")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\n💡 Make sure you've run: python analyze_feedback.py first")
        return None
    
    # Sample random entries
    print(f"\n🎲 Selecting {sample_size} random samples...")
    if len(df) < sample_size:
        sample_size = len(df)
        print(f"   Note: Only {sample_size} samples available")
    
    sample_df = df.sample(n=sample_size, random_state=42)
    
    # Create template with empty labels
    template_df = pd.DataFrame({
        'feedback': sample_df['feedback'],
        'actual_sentiment': ''  # Empty for manual labeling
    })
    
    # Save template
    print(f"\n💾 Saving template to: {output_file}")
    template_df.to_csv(output_file, index=False)
    print(f"✓ Template created with {len(template_df)} samples")
    
    # Instructions
    print("\n" + "="*70)
    print("NEXT STEPS:")
    print("="*70)
    print(f"\n1. Open '{output_file}' in Excel or Google Sheets")
    print("\n2. For each feedback, fill in 'actual_sentiment' column with:")
    print("   • Positive - for positive feedback")
    print("   • Negative - for negative feedback")
    print("   • Neutral - for neutral feedback")
    print("\n3. Save the file")
    print("\n4. Run: python test_accuracy.py")
    print("\n" + "="*70)
    
    # Show examples
    print("\nEXAMPLE LABELING:")
    print("="*70)
    for idx, row in template_df.head(5).iterrows():
        print(f"\nFeedback: {row['feedback'][:60]}...")
        print("Label as: [Positive/Negative/Neutral]")
    
    print("\n" + "="*70)
    print(f"✅ Template ready: {output_file}")
    print("="*70 + "\n")
    
    return template_df


if __name__ == "__main__":
    create_labeling_template(sample_size=50)
