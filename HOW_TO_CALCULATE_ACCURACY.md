# How to Calculate Accuracy of Your Sentiment Analysis System

## Simple 4-Step Process

### Step 1: Collect Student Feedback
Get real student feedback (50-100 samples minimum)

### Step 2: Human Labeling (Ground Truth)
Have humans manually label each feedback as Positive, Negative, or Neutral

Example:
```
Feedback: "The professor is excellent"
Human Label: Positive  ← This is the "correct answer"
```

### Step 3: Run Your System
Let your system predict the sentiment (without seeing the human labels)

```
Feedback: "The professor is excellent"
System Prediction: Positive
```

### Step 4: Compare and Calculate
Compare system predictions vs human labels

```
Accuracy = (Number of Correct Predictions / Total Predictions) × 100
```

---

## Practical Example

### Create a Labeled Dataset

Create `labeled_feedback.csv`:
```csv
feedback,actual_sentiment
"The professor is excellent and explains clearly",Positive
"Terrible class, waste of time",Negative
"The course is okay, nothing special",Neutral
"I love this class! Best teacher ever!",Positive
"Boring lectures, hard to follow",Negative
```

### Run Accuracy Test

```python
from src.accuracy_evaluator import AccuracyEvaluator
from src.preprocess import AdvancedPreprocessor
from src.sentiment_analysis import AdvancedSentimentAnalyzer
import pandas as pd

# Load labeled data
df = pd.read_csv('labeled_feedback.csv')

# Initialize
preprocessor = AdvancedPreprocessor()
analyzer = AdvancedSentimentAnalyzer()
evaluator = AccuracyEvaluator()

# Get predictions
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

print(f"Accuracy: {results['accuracy']:.2f}%")
```

---

## Quick Start: Use the Test Script

I already created a test script with sample data:

```bash
python test_accuracy.py
```

This will:
1. Create 10 labeled samples
2. Run predictions
3. Calculate accuracy
4. Show confusion matrix

---

## Where to Get Labeled Data

### Option 1: Manual Labeling (Recommended)
1. Collect 100 real student feedback samples
2. You and 2 friends label each one
3. Use majority vote as ground truth
4. Save as CSV with columns: `feedback`, `actual_sentiment`

### Option 2: Use Existing Datasets
- **IMDB Movie Reviews** (50,000 labeled reviews)
- **Twitter Sentiment Dataset** (1.6M labeled tweets)
- **Amazon Product Reviews** (labeled)

Adapt these to Positive/Negative/Neutral format

### Option 3: Start Small
Use the test script I created:
```bash
python test_accuracy.py
```

This has 10 pre-labeled samples to get you started!

---

## Expected Accuracy

Based on research papers:

| Model | Typical Accuracy |
|-------|-----------------|
| TextBlob alone | 70-80% |
| VADER alone | 75-85% |
| Your Ensemble | 75-85% |

**Note**: Accuracy depends on:
- Quality of your labeled data
- Domain (student feedback vs general text)
- How clear the sentiment is

---

## Complete Example

### 1. Create Your Test File

`my_test_data.csv`:
```csv
feedback,actual_sentiment
"Amazing professor, learned so much!",Positive
"Worst class ever, total waste",Negative
"It's an average course",Neutral
"Excellent teaching methods",Positive
"Very disappointed with this class",Negative
```

### 2. Run This Code

```python
from src.accuracy_evaluator import AccuracyEvaluator
from src.preprocess import AdvancedPreprocessor
from src.sentiment_analysis import AdvancedSentimentAnalyzer
import pandas as pd

# Load your labeled test data
df = pd.read_csv('my_test_data.csv')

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

# Output:
# Accuracy: 80.00%
# Correct: 4 out of 5
# Confusion Matrix: [shows details]
```

---

## The Key Point

**You MUST have human-labeled data to calculate accuracy!**

```
Without Labels:
System → "This is positive" → ??? (How do you know if it's correct?)

With Labels:
Human → "This is positive" (Ground Truth)
System → "This is positive" (Prediction)
Compare → ✓ Correct! (Accuracy +1)
```

---

## Summary

1. **Collect feedback** (50-100 samples)
2. **Label manually** (Positive/Negative/Neutral)
3. **Run system** to get predictions
4. **Compare** predictions vs labels
5. **Calculate** accuracy percentage

**Quick Start**: Run `python test_accuracy.py` to see it in action!

---

## What You Need Right Now

✅ System is ready (already built)
✅ Accuracy calculator is ready (already created)
❌ You need: Labeled test data

**Action**: Create a CSV with 50-100 labeled feedback samples, then run the accuracy test!
