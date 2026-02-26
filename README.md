# 🎓 Advanced Student Sentiment Analysis System

## Overview
A professional-grade web application that analyzes student feedback using advanced Natural Language Processing (NLP) techniques. Features real-time sentiment analysis, emotion detection, interactive visualizations, and comprehensive insights to help educational institutions understand student opinions and improve teaching quality.

## 🚀 Key Features

### Advanced NLP Analysis
- **Multi-Model Sentiment Analysis**: Ensemble approach using TextBlob and VADER for higher accuracy
- **Emotion Detection**: Identifies joy, anger, sadness, fear, and surprise in feedback
- **Subjectivity Analysis**: Measures how subjective or objective the feedback is
- **Confidence Scoring**: Provides confidence levels for each prediction

### Interactive Web Interface
- **Real-Time CSV Upload**: Drag-and-drop or click to upload feedback files
- **Live Progress Tracking**: Visual progress bar during analysis
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Professional UI**: Modern gradient design with smooth animations

### Comprehensive Visualizations
- **Sentiment Distribution**: Interactive pie and bar charts
- **Confidence Analysis**: Histogram showing prediction confidence
- **Emotion Radar Chart**: Visual representation of detected emotions
- **Word Cloud**: Most frequent words in feedback
- **Scatter Plots**: Confidence vs Subjectivity analysis
- **Top Keywords**: Bar chart of most common terms

### Advanced Analytics
- **Statistical Summary**: Total counts, percentages, averages
- **AI-Generated Insights**: Automatic interpretation of results
- **Sample Feedback**: Top examples for each sentiment category
- **Downloadable Reports**: Export analysis results as CSV

## 📁 Project Structure
```
Student_Sentiment_Analysis/
│
├── data/
│   └── feedback.csv              # Sample dataset
│
├── src/
│   ├── preprocess.py             # Advanced text preprocessing
│   ├── sentiment_analysis.py     # Multi-model sentiment engine
│   ├── visualize.py              # Interactive Plotly visualizations
│   └── analytics.py              # Statistical analysis & insights
│
├── templates/
│   └── index.html                # Web interface
│
├── static/
│   ├── css/
│   │   └── style.css             # Modern styling
│   └── js/
│       └── main.js               # Real-time interactions
│
├── uploads/                      # Uploaded CSV files
├── reports/                      # Generated analysis reports
├── app.py                        # Flask web application
├── requirements.txt              # Python dependencies
└── README.md                     # Documentation
```

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Clone or Download Project
```bash
cd Student_Sentiment_Analysis
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Download NLTK Data
```python
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"
```

## 🚀 Usage

### Start the Web Application
```bash
python app.py
```

### Access the Application
Open your browser and navigate to:
```
http://localhost:5000
```

### Analyze Feedback
1. Click "Choose File" and select a CSV file
2. CSV must contain a column named "feedback"
3. Click "Start Analysis" to begin processing
4. View real-time results with interactive charts
5. Download the detailed report

### Sample CSV Format
```csv
feedback
The professor explains concepts very clearly and makes learning enjoyable.
Terrible experience. The lectures are boring and hard to follow.
Average class. Nothing special but gets the job done.
```

## 🎯 Advanced Features Explained

### 1. Ensemble Sentiment Analysis
Combines TextBlob (linguistic approach) and VADER (lexicon-based) for improved accuracy:
- TextBlob: Analyzes grammatical structure and context
- VADER: Specialized for social media and short texts
- Ensemble: Averages both scores for balanced results

### 2. Emotion Detection
Uses keyword matching to identify five core emotions:
- **Joy**: happy, great, excellent, amazing, wonderful
- **Anger**: angry, hate, terrible, awful, worst
- **Sadness**: sad, disappointed, unhappy, depressed
- **Fear**: afraid, scared, worried, anxious
- **Surprise**: surprised, shocked, unexpected

### 3. Confidence Scoring
Measures how certain the model is about its prediction:
- High confidence (>0.5): Strong sentiment indicators
- Medium confidence (0.2-0.5): Moderate sentiment
- Low confidence (<0.2): Neutral or ambiguous text

### 4. Subjectivity Analysis
Determines if feedback is opinion-based or factual:
- High subjectivity (>0.5): Personal opinions and feelings
- Low subjectivity (<0.5): Objective statements and facts

## 📊 Technologies Used

### Backend
- **Flask**: Web framework for Python
- **Pandas**: Data manipulation and analysis
- **NLTK**: Natural language processing toolkit
- **TextBlob**: Simple NLP library
- **VADER**: Sentiment analysis tool
- **scikit-learn**: Machine learning utilities

### Frontend
- **HTML5**: Modern semantic markup
- **CSS3**: Gradient designs and animations
- **JavaScript**: Real-time interactions
- **Plotly**: Interactive data visualizations

### NLP Techniques
- Tokenization and lemmatization
- Stopword removal
- TF-IDF vectorization
- Sentiment polarity analysis
- Emotion keyword matching

## 🎓 Viva Questions & Answers

**Q: What is the purpose of this project?**
A: This project analyzes student feedback using NLP to determine sentiment (Positive, Negative, Neutral), detect emotions, and provide actionable insights to educational institutions for improving teaching quality.

**Q: Which NLP techniques are used?**
A: Text preprocessing (tokenization, lemmatization, stopword removal), ensemble sentiment analysis (TextBlob + VADER), emotion detection, subjectivity analysis, and TF-IDF for keyword extraction.

**Q: Why use ensemble approach?**
A: Combining multiple models improves accuracy by leveraging different strengths - TextBlob excels at grammatical analysis while VADER handles informal text better.

**Q: How does real-time analysis work?**
A: Users upload CSV files via Flask backend, which processes each feedback entry through the NLP pipeline, stores results, and returns JSON data to update the frontend dynamically.

**Q: What makes this project advanced?**
A: Multi-model sentiment analysis, emotion detection, confidence scoring, interactive visualizations, web-based interface, real-time processing, and comprehensive analytics dashboard.

**Q: How can institutions use this?**
A: Upload course feedback, identify problem areas (high negative sentiment), recognize excellent teaching (high positive sentiment), track trends over time, and make data-driven improvements.

## 🔧 Customization

### Add Custom Emotion Keywords
Edit `src/sentiment_analysis.py`:
```python
self.emotion_keywords = {
    'joy': ['happy', 'great', 'your_keyword'],
    # Add more emotions
}
```

### Modify Sentiment Thresholds
Adjust sensitivity in `src/sentiment_analysis.py`:
```python
if compound >= 0.05:  # Change threshold
    return 'Positive', compound
```

### Change Color Scheme
Edit `static/css/style.css`:
```css
background: linear-gradient(135deg, #your-color1 0%, #your-color2 100%);
```

## 📈 Future Enhancements
- Deep learning models (BERT, RoBERTa)
- Multi-language support
- Aspect-based sentiment analysis
- Trend analysis over time
- Email notifications for negative feedback
- Integration with LMS platforms
- Mobile application

## 🐛 Troubleshooting

**Issue**: NLTK data not found
```bash
python -c "import nltk; nltk.download('all')"
```

**Issue**: Port 5000 already in use
```python
# Change port in app.py
app.run(debug=True, port=5001)
```

**Issue**: CSV upload fails
- Ensure CSV has "feedback" column
- Check file size (<16MB)
- Verify CSV encoding (UTF-8)

## 📝 License
This project is open-source and available for educational purposes.

## 👨‍💻 Author
Created for advanced NLP and web development demonstration.

## 🙏 Acknowledgments
- TextBlob and VADER sentiment analysis libraries
- Plotly for interactive visualizations
- Flask framework for web development
- NLTK for NLP preprocessing tools
