# How to Create a Labeled Dataset for Accuracy Testing

## What is a Labeled Dataset?

A labeled dataset is a collection of feedback with **human-verified sentiment labels**.

Example:
```csv
feedback,actual_sentiment
"The professor is excellent",Positive
"Boring lectures",Negative
"Average course",Neutral
```

---

## Method 1: Manual Labeling (Most Accurate)

### Step 1: Extract Sample Data

Run this to create a sample file:
```bash
python create_labeling_template.py
```

This creates `feedback_to_label.csv` with 50 random samples.

### Step 2: Open in Excel/Google Sheets

1. Open `feedback_to_label.csv`
2. You'll see columns: `feedback` and `actual_sentiment`

### Step 3: Label Each Feedback

Read each feedback and assign:
- **Positive**: Good, happy, satisfied feedback
- **Negative**: Bad, unhappy, dissatisfied feedback  
- **Neutral**: Neither positive nor negative, factual statements

Example:
```
Feedback: "The professor explains clearly and is very helpful"
Label: Positive

Feedback: "Terrible class, waste of time"
Label: Negative

Feedback: "The course covers basic topics"
Label: Neutral
```

### Step 4: Save and Test

1. Save as `labeled_feedback.csv`
2. Run: `python test_accuracy.py`

---

## Method 2: Quick Labeling Tool (Interactive)

### Step 1: Run the Labeling Tool
```bash
python label_feedback.py
```

### Step 2: Label Interactively

The tool will show you feedback one by one:
```
Feedback: "Great professor!"
Is this Positive, Negative, or Neutral? (p/n/u): p
✓ Labeled as Positive

Feedback: "Boring class"
Is this Positive, Negative, or Neutral? (p/n/u): n
✓ Labeled as Negative
```

### Step 3: Automatic Save

Labels are saved to `labeled_feedback.csv` automatically.

---

## Method 3: Use Existing Predictions (Quick but Less Accurate)

### Step 1: Review Predictions

Open `feedback_analysis_results.csv` (already created)

### Step 2: Manually Verify

1. Read each feedback
2. Check if predicted sentiment is correct
3. Fix incorrect ones

### Step 3: Rename Column

Change `sentiment` column to `actual_sentiment`

### Step 4: Test Accuracy
```bash
python test_accuracy.py
```

---

## Labeling Guidelines

### Positive Examples:
- "Excellent professor"
- "Great teaching methods"
- "Very helpful and clear"
- "I love this class"
- "Best course ever"

### Negative Examples:
- "Terrible experience"
- "Boring lectures"
- "Waste of time"
- "Very confusing"
- "Poor teaching"

### Neutral Examples:
- "Average course"
- "The class is okay"
- "Nothing special"
- "Standard teaching"
- "Meets expectations"

### Tips:
1. **Be consistent**: Use same criteria for all feedback
2. **Consider context**: Read the whole feedback
3. **When in doubt**: Choose Neutral
4. **Get help**: Have 2-3 people label the same data
5. **Start small**: Label 50-100 samples first

---

## How Many Labels Do You Need?

| Sample Size | Accuracy Reliability |
|-------------|---------------------|
| 20-50 | Basic estimate |
| 50-100 | Good estimate |
| 100-200 | Reliable estimate |
| 200+ | Very reliable |

**Recommendation: Start with 50 samples**

---

## Quality Checks

### Inter-Rater Reliability

Have 2-3 people label the same 20 samples:
- If they agree on 80%+: Good quality
- If they agree on 60-80%: Acceptable
- If they agree on <60%: Need clearer guidelines

### Common Mistakes to Avoid

❌ **Don't label based on predictions**
✓ **Label based on your own judgment**

❌ **Don't rush**
✓ **Take time to read carefully**

❌ **Don't be inconsistent**
✓ **Use same criteria throughout**

---

## After Labeling

### Test Accuracy
```bash
python test_accuracy.py
```

### Expected Results
- **80-90%**: Excellent
- **70-80%**: Good
- **60-70%**: Fair
- **<60%**: Needs improvement

---

## Tools Provided

1. **`create_labeling_template.py`** - Creates sample file to label
2. **`label_feedback.py`** - Interactive labeling tool
3. **`test_accuracy.py`** - Tests accuracy on labeled data

---

## Quick Start

```bash
# Step 1: Create template
python create_labeling_template.py

# Step 2: Label interactively
python label_feedback.py

# Step 3: Test accuracy
python test_accuracy.py
```

That's it! 🎯
