# 🎓 Student Sentiment Analysis System

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Production%20Ready-success.svg)]()

A professional-grade web application for analyzing student feedback using advanced Natural Language Processing (NLP) techniques. Features real-time sentiment analysis, emotion detection, interactive visualizations, and comprehensive insights.

![Demo](https://via.placeholder.com/800x400/667eea/ffffff?text=Student+Sentiment+Analysis+Dashboard)

## ✨ Features

### 🎯 Core Capabilities
- **Multi-Model Sentiment Analysis** - Ensemble approach using TextBlob + VADER
- **Emotion Detection** - Identifies joy, anger, sadness, fear, and surprise
- **Real-Time Processing** - Instant analysis with progress tracking
- **Interactive Visualizations** - Plotly charts, radar plots, word clouds
- **Actionable Insights** - Teaching strategy recommendations
- **Batch Processing** - Handle 1000+ feedback entries efficiently

### 📊 Analysis Features
- Sentiment classification (Positive/Negative/Neutral)
- Confidence scoring for predictions
- Subjectivity analysis (Opinion vs Fact)
- Keyword extraction with TF-IDF
- Statistical summaries and reports
- Downloadable CSV results

### 🎨 User Interface
- Modern, responsive web design
- Drag-and-drop file upload
- Real-time progress tracking
- Interactive charts and graphs
- Professional PDF reports
- Mobile-friendly interface

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/Student_Sentiment_Analysis.git
cd Student_Sentiment_Analysis

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download NLTK data
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"

# Run the application
python app.py
```

### Access the Application
Open your browser and navigate to: `http://localhost:5000`

## 📖 Usage

### 1. Upload Feedback
- Click "Choose File" and select a CSV file
- CSV must contain a "feedback" column
- Supports multiple file upload

### 2. Analyze
- Click "Start Analysis"
- Watch real-time progress
- View interactive results

### 3. Export Results
- Download CSV reports
- Generate PDF summaries
- View detailed insights

### Sample CSV Format
```csv
feedback
The professor explains concepts very clearly and makes learning enjoyable.
Terrible experience. The lectures are boring and hard to follow.
Average class. Nothing special but gets the job done.
```

## 🛠️ Technology Stack

### Backend
- **Flask** - Web framework
- **Pandas** - Data manipulation
- **NLTK** - Natural language processing
- **TextBlob** - Sentiment analysis
- **VADER** - Social media sentiment
- **scikit-learn** - Machine learning utilities

### Frontend
- **HTML5/CSS3** - Modern UI
- **JavaScript** - Interactive features
- **Plotly** - Data visualizations
- **Responsive Design** - Mobile-friendly

### NLP Techniques
- Tokenization & Lemmatization
- Stopword removal
- TF-IDF vectorization
- Ensemble sentiment analysis
- Emotion keyword matching
- Linguistic rule enhancement

## 📊 Accuracy

- **Expected Accuracy**: 75-85% on student feedback
- **Models Used**: TextBlob + VADER ensemble
- **Approach**: Lexicon-based with rule enhancement
- **Testing**: Supports custom labeled datasets

### Test Accuracy
```bash
# Create labeled dataset
python create_labeling_template.py

# Label interactively
python label_feedback.py

# Test accuracy
python test_accuracy.py
```

## 📁 Project Structure

```
Student_Sentiment_Analysis/
├── src/
│   ├── preprocess.py              # Text preprocessing
│   ├── sentiment_analysis.py      # Sentiment engine
│   ├── sentiment_analysis_improved.py  # Optimized version
│   ├── visualize.py               # Plotly visualizations
│   ├── analytics.py               # Statistical analysis
│   ├── scalable_analyzer.py       # Large dataset processing
│   └── accuracy_evaluator.py      # Accuracy testing
├── templates/
│   └── index.html                 # Web interface
├── static/
│   ├── css/style.css              # Styling
│   └── js/main.js                 # Frontend logic
├── data/
│   └── feedback.csv               # Sample dataset
├── uploads/                       # Uploaded files
├── reports/                       # Generated reports
├── app.py                         # Flask application
├── requirements.txt               # Dependencies
└── README.md                      # Documentation
```

## 📚 Documentation

- [Algorithms & Methods](ALGORITHMS_AND_METHODS.md) - Technical details
- [Accuracy Testing Guide](ACCURACY_TESTING_GUIDE.md) - How to test
- [Creating Labeled Datasets](HOW_TO_CREATE_LABELED_DATASET.md) - Labeling guide
- [Improving Accuracy](IMPROVE_ACCURACY_GUIDE.md) - Optimization tips
- [LDA Explanation](LDA_EXPLANATION.md) - Topic modeling

## 🎯 Use Cases

- **Course Evaluation** - Analyze student course feedback
- **Teaching Quality** - Assess teaching effectiveness
- **Institutional Research** - Educational sentiment analysis
- **Continuous Improvement** - Identify areas for enhancement
- **Trend Analysis** - Track sentiment over time

## 🔧 Configuration

### Adjust Sentiment Thresholds
Edit `src/sentiment_analysis.py`:
```python
if compound >= 0.05:  # Adjust threshold
    return 'Positive', compound
```

### Add Custom Keywords
```python
self.student_positive_keywords = {
    'engaging': 0.8,
    'your_keyword': 0.7
}
```

## 📈 Performance

- **Processing Speed**: ~0.1-0.3 seconds per feedback
- **Scalability**: Handles 1000+ entries
- **Accuracy**: 75-85% typical
- **Real-time**: Live progress tracking

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Harshit**
- GitHub: [@yourusername](https://github.com/yourusername)
- Email: your.email@example.com

## 🙏 Acknowledgments

- TextBlob and VADER sentiment analysis libraries
- Plotly for interactive visualizations
- Flask framework for web development
- NLTK for NLP preprocessing tools

## 📞 Support

For support, email your.email@example.com or open an issue on GitHub.

## 🔮 Future Enhancements

- [ ] Deep learning models (BERT, RoBERTa)
- [ ] Multi-language support
- [ ] Aspect-based sentiment analysis
- [ ] Trend analysis over time
- [ ] Mobile application
- [ ] LMS integration
- [ ] Email notifications
- [ ] API endpoints

## ⭐ Star History

If you find this project useful, please consider giving it a star!

---

**Made with ❤️ for Educational Institutions**
