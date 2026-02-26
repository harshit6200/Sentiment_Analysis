# 🚀 Complete Installation & Usage Guide

## 📋 Prerequisites

Before starting, ensure you have:
- ✅ Python 3.8 or higher installed
- ✅ pip package manager
- ✅ Internet connection (for downloading packages)
- ✅ 500MB free disk space

### Check Python Version
```bash
python --version
```
Should show: Python 3.8.x or higher

---

## 🔧 Installation Methods

### Method 1: Automated Setup (Recommended)

**Step 1**: Navigate to project directory
```bash
cd Student_Sentiment_Analysis
```

**Step 2**: Run setup script
```bash
python setup.py
```

This automatically:
- Installs all required packages
- Downloads NLTK data
- Creates necessary directories

**Step 3**: Start the application
```bash
python app.py
```

**Step 4**: Open browser
```
http://localhost:5000
```

---

### Method 2: Manual Installation

**Step 1**: Install dependencies
```bash
pip install -r requirements.txt
```

**Step 2**: Download NLTK data
```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"
```

**Step 3**: Create directories
```bash
mkdir uploads
mkdir reports
```

**Step 4**: Start application
```bash
python app.py
```

---

## 🎯 Usage Guide

### Option 1: Web Interface (Recommended)

**1. Start the Web Server**
```bash
python app.py
```

**2. Open Browser**
Navigate to: `http://localhost:5000`

**3. Upload CSV File**
- Click "Choose File" button
- Select a CSV file with "feedback" column
- Wait for upload confirmation

**4. Start Analysis**
- Click "Start Analysis" button
- Watch real-time progress bar
- Wait for results (5-30 seconds depending on size)

**5. View Results**
- Interactive charts and visualizations
- Statistical summary
- AI-generated insights
- Sample feedback examples

**6. Download Report**
- Click "Download Report" button
- Get CSV file with complete analysis

**7. New Analysis**
- Click "New Analysis" button
- Upload different file

---

### Option 2: Command Line Demo

**Run Demo Script**
```bash
python demo.py
```

This will:
- Analyze sample feedback.csv
- Display results in terminal
- Save report to reports/demo_analysis.csv

---

### Option 3: Basic Script

**Run Main Script**
```bash
python main.py
```

This will:
- Analyze data/feedback.csv
- Show sentiment for each feedback
- Display summary statistics

---

## 📁 CSV File Format

Your CSV file must have a column named "feedback":

### ✅ Correct Format
```csv
feedback
The professor is excellent and explains concepts clearly.
Terrible experience. Very disappointed with the course.
Average class. Nothing special.
```

### ❌ Incorrect Format
```csv
comment,rating
Good class,5
Bad class,2
```

**Fix**: Rename "comment" column to "feedback"

---

## 🎨 Features Walkthrough

### 1. Upload Section
- **Drag & Drop**: Drag CSV file onto upload area
- **Click Upload**: Click button to browse files
- **Validation**: Automatic format checking
- **Feedback**: Shows file name and row count

### 2. Progress Section
- **Progress Bar**: Visual indication of analysis
- **Status Text**: Current processing stage
- **Time Estimate**: Based on file size

### 3. Results Dashboard

**Statistics Cards**
- Positive count and percentage
- Negative count and percentage
- Neutral count and percentage
- Total feedback and average confidence

**Key Insights**
- AI-generated observations
- Actionable recommendations
- Alert for concerning trends

**Interactive Charts**
1. **Pie Chart**: Sentiment distribution
2. **Bar Chart**: Sentiment counts
3. **Confidence Histogram**: Score distribution
4. **Emotion Radar**: 5 emotions detected
5. **Word Cloud**: Most frequent words
6. **Scatter Plot**: Confidence vs Subjectivity
7. **Keywords Chart**: Top 10 keywords

**Sample Feedback**
- Top 3 positive examples
- Top 3 negative examples
- Top 3 neutral examples
- Confidence scores shown

**Action Buttons**
- Download Report (CSV)
- New Analysis (reset)

---

## 🔍 Understanding Results

### Sentiment Categories

**Positive** (Score > 0.1)
- Indicates satisfaction
- Examples: "excellent", "great", "love"
- Color: Green

**Negative** (Score < -0.1)
- Indicates dissatisfaction
- Examples: "terrible", "hate", "awful"
- Color: Red

**Neutral** (-0.1 ≤ Score ≤ 0.1)
- Indicates neutral opinion
- Examples: "okay", "average", "fine"
- Color: Gray

### Confidence Score (0-1)

**High Confidence (0.5-1.0)**
- Strong sentiment indicators
- Clear positive or negative words
- Reliable prediction

**Medium Confidence (0.2-0.5)**
- Moderate sentiment
- Mixed signals
- Generally reliable

**Low Confidence (0.0-0.2)**
- Weak sentiment indicators
- Ambiguous text
- May need manual review

### Subjectivity Score (0-1)

**Highly Subjective (0.5-1.0)**
- Personal opinions
- Emotional language
- Example: "I love this class!"

**Objective (0.0-0.5)**
- Factual statements
- Neutral language
- Example: "The class is at 9 AM"

### Emotions Detected

**Joy**: happy, great, excellent, amazing, wonderful
**Anger**: angry, hate, terrible, awful, worst
**Sadness**: sad, disappointed, unhappy, depressed
**Fear**: afraid, scared, worried, anxious
**Surprise**: surprised, shocked, unexpected

---

## 🐛 Troubleshooting

### Problem: Module not found error
```
ModuleNotFoundError: No module named 'flask'
```
**Solution**:
```bash
pip install -r requirements.txt
```

---

### Problem: NLTK data not found
```
LookupError: Resource punkt not found
```
**Solution**:
```bash
python -c "import nltk; nltk.download('all')"
```

---

### Problem: Port 5000 already in use
```
OSError: [Errno 48] Address already in use
```
**Solution**: Edit app.py, change last line:
```python
app.run(debug=True, port=5001)  # Change to 5001
```

---

### Problem: CSV upload fails
```
Error: CSV must contain a "feedback" column
```
**Solution**: 
- Open CSV in Excel/Notepad
- Rename column to "feedback"
- Save and try again

---

### Problem: File too large
```
Error: File size exceeds limit
```
**Solution**:
- Split CSV into smaller files
- Or edit app.py to increase limit:
```python
app.config['MAX_CONTENT_LENGTH'] = 32 * 1024 * 1024  # 32MB
```

---

### Problem: Analysis takes too long
**Solution**:
- Reduce file size
- Close other applications
- Check system resources

---

## 💡 Tips & Best Practices

### For Best Results

**1. Clean Data**
- Remove empty rows
- Fix encoding issues
- Ensure UTF-8 format

**2. Quality Feedback**
- Complete sentences work better
- Avoid very short text (<5 words)
- English language only (current version)

**3. File Size**
- Optimal: 100-1000 rows
- Maximum: 10,000 rows
- Larger files: split into batches

**4. Browser**
- Use modern browser (Chrome, Firefox, Edge)
- Enable JavaScript
- Clear cache if issues

### Performance Optimization

**For Large Files**:
1. Close unnecessary applications
2. Use demo.py for command-line processing
3. Process in batches
4. Consider upgrading Python packages

**For Faster Analysis**:
1. Remove duplicate feedback
2. Preprocess data externally
3. Use SSD storage
4. Increase system RAM

---

## 📊 Sample Datasets

### Included Sample
- Location: `data/feedback.csv`
- Rows: 50
- Mix of positive, negative, neutral

### Create Your Own
```csv
feedback
Your feedback text here
Another feedback entry
More student comments
```

### Download More Samples
- Kaggle: Student feedback datasets
- UCI ML Repository: Text datasets
- Create from Google Forms surveys

---

## 🎓 For Academic Presentation

### Demo Preparation

**1. Before Presentation**
- Run `python setup.py`
- Test with sample data
- Prepare 2-3 CSV files
- Practice navigation

**2. During Presentation**
- Start with `python app.py`
- Open browser to localhost:5000
- Upload pre-prepared CSV
- Explain each visualization
- Show insights generation
- Download report

**3. Backup Plan**
- Run `python demo.py` if web fails
- Show code in IDE
- Explain architecture
- Discuss algorithms

### Key Points to Highlight

✅ Multi-model ensemble approach
✅ Real-time web interface
✅ Interactive visualizations
✅ Emotion detection
✅ Confidence scoring
✅ AI-generated insights
✅ Production-ready code
✅ Modular architecture

---

## 📞 Support

### Documentation Files
- `README.md` - Project overview
- `QUICKSTART.md` - Quick setup guide
- `DOCUMENTATION.md` - Technical details
- `FEATURES.md` - Advanced features

### Common Issues
Check troubleshooting section above

### Code Structure
- `app.py` - Web application
- `src/` - Core modules
- `templates/` - HTML files
- `static/` - CSS/JS files

---

## ✅ Verification Checklist

Before presentation, verify:

- [ ] Python 3.8+ installed
- [ ] All packages installed
- [ ] NLTK data downloaded
- [ ] Directories created
- [ ] Sample CSV works
- [ ] Web interface loads
- [ ] Charts display correctly
- [ ] Download works
- [ ] Demo script runs
- [ ] Documentation reviewed

---

## 🎉 Success!

If you see the web interface and can analyze feedback, you're all set!

**Next Steps**:
1. Try with your own data
2. Explore all visualizations
3. Read DOCUMENTATION.md for technical details
4. Prepare for viva using provided Q&A
5. Customize for your needs

**Enjoy your advanced sentiment analysis system! 🚀**
