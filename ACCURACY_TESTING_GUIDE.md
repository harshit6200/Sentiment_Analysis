# How to Test Accuracy of the Sentiment Analysis System

## Overview
This guide explains how to evaluate the accuracy of your sentiment analysis system using ground truth labels.

## Prerequisites
Your system uses **TextBlob** and **VADER** which are pre-trained models. To test accuracy, you need:
1. A labeled dataset (feedback with human-verified sentiment labels)
2. The accuracy evaluation module (already created)

## Method 1: Quick Test with Sample Data

### Step 1: Run the Test Script
```bash
python test_accuracy.py
```

This will:
- Create a small test dataset with 10 labeled samples
- Run predictions using your sentiment analyzer
- Calculate accuracy, confusion matrix, and classification metrics
- Display detailed results

### Expected Output:
```
SENTIMENT ANALYSIS ACCURACY EVALUATION
============================================================

Overall Accuracy: 90.00%
Total Predictions: 10
Correct Predictions: 9
Incorrect Predictions: 1

CONFUSION MATRIX
------------------------------------------------------------
                Predicted
              Pos   Neg   Neu
Actual Positive    4     0     0
Actual Negative    0     3     0
Actual Neutral     1     0     2

PER-CLASS METRICS
------------------------------------------------------------
Class        Precision    Recall       F1-Score    
------------------------------------------------------------
Positive         80.00%    100.00%      88.89%
Negative        100.00%    100.00%     100.00%
Neutral         100.00%     66.67%      80.00%
```

## Method 2: Test with Your Own Labeled Dataset

### Step 1: Prepare Your CSV File
Create a CSV file with two columns:
- `feedback`: The student feedback text
- `actual_sentiment`: Human-labeled sentiment (Positive/Negative/Neutral)

Example CSV (`labeled_feedback.csv`):
```csv
feedback,actual_sentiment
"The professor is excellent",Positive
"Boring lectures",Negative
"Average teaching",Neutral
```

### Step 2: Run Evaluation
```python
from src.accuracy_evaluator import AccuracyEvaluator
from src.preprocess import AdvancedPreprocessor
from src.sentiment_analysis import AdvancedSentimentAnalyzer
import pandas as pd

# Load your labeled data
df = pd.read_csv('labeled_feedback.csv')

# Initialize components
preprocessor = AdvancedPreprocessor()
analyzer = AdvancedSentimentAnalyzer()
evaluator = AccuracyEvaluator()

# Run predictions
predictions = []
for feedback in df['feedback']:
    preprocessed = preprocessor.preprocess(feedback)
    result = analyzer.analyze_comprehensive(preprocessed)
    predictions.append(result['sentiment'])

# Calculate accuracy
results = evaluator.calculate_accuracy(
    predictions=predictions,
    ground_truth=df['actual_sentiment'].tolist()
)

# Display results
evaluator.print_results()
```

## Method 3: Use Standard Benchmark Datasets

### Option A: Movie Reviews Dataset
```python
# Download IMDB or similar sentiment dataset
# These datasets have thousands of labeled reviews
# Adapt the labels to Positive/Negative/Neutral format
```

### Option B: Twitter Sentiment Dataset
```python
# Use publicly available Twitter sentiment datasets
# These are pre-labeled by humans
```

## Understanding the Metrics

### 1. Accuracy
```
Accuracy = (Correct Predictions / Total Predictions) × 100
```
- **Good**: > 80%
- **Excellent**: > 90%
- **Outstanding**: > 95%

### 2. Confusion Matrix
Shows where the model makes mistakes:
```
                Predicted
              Pos   Neg   Neu
Actual Pos    [TP]  [FN]  [FN]
Actual Neg    [FP]  [TN]  [FN]
Actual Neu    [FP]  [FP]  [TN]
```

### 3. Precision, Recall, F1-Score
- **Precision**: Of all positive predictions, how many were correct?
- **Recall**: Of all actual positives, how many did we find?
- **F1-Score**: Harmonic mean of precision and recall

## Expected Accuracy for Your System

Based on published research:
- **TextBlob**: ~70-80% accuracy on general text
- **VADER**: ~80-85% accuracy on social media text
- **Your Ensemble**: ~75-85% accuracy (expected)

## Why Your System is Ready to Test

✅ **Yes, your system is ready!** Here's why:

1. **Pre-trained Models**: TextBlob and VADER are already trained on large datasets
2. **No Training Required**: You're using lexicon-based methods, not machine learning that needs training
3. **Immediate Testing**: You can test accuracy right away with labeled data
4. **Evaluation Module**: The accuracy evaluator is now included

## Important Notes

### Your System Uses Pre-trained Models
- TextBlob and VADER were trained by their creators on large datasets
- You don't need to train them yourself
- You only need to TEST their accuracy on YOUR specific domain (student feedback)

### Testing vs Training
- **Training**: Teaching a model from scratch (NOT needed for your system)
- **Testing**: Checking how well it performs (WHAT YOU SHOULD DO)

### Domain-Specific Accuracy
- General sentiment models may have different accuracy on student feedback
- Test with student-specific data to get realistic accuracy numbers
- Your ensemble approach should improve accuracy over individual models

## Recommended Testing Strategy

1. **Start Small**: Test with 50-100 manually labeled samples
2. **Expand**: Get 500-1000 labeled samples for robust testing
3. **Validate**: Have multiple people label the same feedback to ensure quality
4. **Report**: Use the confusion matrix to identify where improvements are needed

## Sample Test Results Format

```
Test Dataset: 500 Student Feedback Samples
Ground Truth: Manually labeled by 3 reviewers

Results:
- Overall Accuracy: 82.4%
- Positive Precision: 85.2%
- Negative Precision: 88.1%
- Neutral Precision: 73.5%

Conclusion: System performs well on clearly positive/negative feedback,
but struggles with neutral/ambiguous cases.
```

## Next Steps

1. Run `python test_accuracy.py` to see sample results
2. Create your own labeled dataset with real student feedback
3. Use the accuracy evaluator to test on your data
4. Document the results in your project report
5. Use confusion matrix to identify improvement areas

---

**Your system is production-ready for testing!** The models are pre-trained, and you just need labeled data to evaluate performance.
