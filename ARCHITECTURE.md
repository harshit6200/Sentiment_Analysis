# 🏗️ System Architecture & Workflow

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                           │
│                    (Web Browser - Port 5000)                     │
│                                                                   │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │ Upload CSV   │  │  Progress    │  │   Results    │          │
│  │   Section    │  │    Bar       │  │  Dashboard   │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
└────────────────────────────┬──────────────────────────────────┘
                             │ HTTP Requests (AJAX)
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      FLASK WEB SERVER                            │
│                         (app.py)                                 │
│                                                                   │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │   /upload    │  │  /analyze    │  │  /download   │          │
│  │   Route      │  │   Route      │  │    Route     │          │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘          │
│         │                  │                  │                  │
│         ▼                  ▼                  ▼                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │ File Handler │  │   Analysis   │  │    Report    │          │
│  │  Validator   │  │   Engine     │  │   Generator  │          │
│  └──────────────┘  └──────┬───────┘  └──────────────┘          │
└─────────────────────────────┼──────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      NLP PROCESSING LAYER                        │
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │              PREPROCESSING MODULE                         │   │
│  │              (src/preprocess.py)                          │   │
│  │                                                            │   │
│  │  Raw Text → Lowercase → Clean → Tokenize → Remove        │   │
│  │             Stopwords → Lemmatize → Processed Text        │   │
│  └────────────────────────┬─────────────────────────────────┘   │
│                            │                                     │
│                            ▼                                     │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │         SENTIMENT ANALYSIS MODULE                         │   │
│  │         (src/sentiment_analysis.py)                       │   │
│  │                                                            │   │
│  │  ┌──────────────┐              ┌──────────────┐          │   │
│  │  │   TextBlob   │              │    VADER     │          │   │
│  │  │   Analysis   │              │   Analysis   │          │   │
│  │  │  (Grammar)   │              │  (Lexicon)   │          │   │
│  │  └──────┬───────┘              └──────┬───────┘          │   │
│  │         │                              │                  │   │
│  │         └──────────┬───────────────────┘                  │   │
│  │                    ▼                                      │   │
│  │         ┌──────────────────────┐                         │   │
│  │         │  Ensemble Averaging  │                         │   │
│  │         └──────────┬───────────┘                         │   │
│  │                    │                                      │   │
│  │         ┌──────────┴───────────┐                         │   │
│  │         ▼                      ▼                         │   │
│  │  ┌─────────────┐        ┌─────────────┐                 │   │
│  │  │  Sentiment  │        │   Emotion   │                 │   │
│  │  │   + Score   │        │  Detection  │                 │   │
│  │  └─────────────┘        └─────────────┘                 │   │
│  └────────────────────────┬─────────────────────────────────┘   │
└───────────────────────────┼──────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│                    ANALYTICS & VISUALIZATION                     │
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │              ANALYTICS ENGINE                             │   │
│  │              (src/analytics.py)                           │   │
│  │                                                            │   │
│  │  • Calculate Statistics                                   │   │
│  │  • Extract Keywords (TF-IDF)                              │   │
│  │  • Generate Insights                                      │   │
│  │  • Get Sample Examples                                    │   │
│  └────────────────────────┬─────────────────────────────────┘   │
│                            │                                     │
│                            ▼                                     │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │           VISUALIZATION MODULE                            │   │
│  │           (src/visualize.py)                              │   │
│  │                                                            │   │
│  │  • Pie Chart (Distribution)                               │   │
│  │  • Bar Chart (Counts)                                     │   │
│  │  • Histogram (Confidence)                                 │   │
│  │  • Radar Chart (Emotions)                                 │   │
│  │  • Word Cloud (Keywords)                                  │   │
│  │  • Scatter Plot (Confidence vs Subjectivity)              │   │
│  │  • Bar Chart (Top Keywords)                               │   │
│  └────────────────────────┬─────────────────────────────────┘   │
└───────────────────────────┼──────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│                      DATA STORAGE LAYER                          │
│                                                                   │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │   uploads/   │  │   reports/   │  │    data/     │          │
│  │  (User CSV)  │  │  (Analysis)  │  │  (Samples)   │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
└─────────────────────────────────────────────────────────────────┘
```

---

## Data Flow Diagram

```
┌─────────┐
│  USER   │
└────┬────┘
     │ 1. Upload CSV
     ▼
┌─────────────────┐
│  Flask Server   │
│  File Handler   │
└────┬────────────┘
     │ 2. Validate & Save
     ▼
┌─────────────────┐
│  Read CSV File  │
│  Load into DF   │
└────┬────────────┘
     │ 3. For each row
     ▼
┌─────────────────────────────────────┐
│         Preprocessing               │
│  • Clean text                       │
│  • Tokenize                         │
│  • Remove stopwords                 │
│  • Lemmatize                        │
└────┬────────────────────────────────┘
     │ 4. Processed text
     ▼
┌─────────────────────────────────────┐
│      Sentiment Analysis             │
│  ┌──────────┐    ┌──────────┐      │
│  │ TextBlob │    │  VADER   │      │
│  └────┬─────┘    └────┬─────┘      │
│       └───────┬────────┘            │
│               ▼                     │
│         Ensemble Score              │
└────┬────────────────────────────────┘
     │ 5. Sentiment + Confidence
     ▼
┌─────────────────────────────────────┐
│      Emotion Detection              │
│  • Scan for emotion keywords        │
│  • Count occurrences                │
└────┬────────────────────────────────┘
     │ 6. Emotion scores
     ▼
┌─────────────────────────────────────┐
│      Collect Results                │
│  • Sentiment                        │
│  • Confidence                       │
│  • Emotions                         │
│  • Subjectivity                     │
└────┬────────────────────────────────┘
     │ 7. Results DataFrame
     ▼
┌─────────────────────────────────────┐
│      Analytics Engine               │
│  • Calculate statistics             │
│  • Extract keywords                 │
│  • Generate insights                │
│  • Get examples                     │
└────┬────────────────────────────────┘
     │ 8. Analytics data
     ▼
┌─────────────────────────────────────┐
│      Visualization                  │
│  • Create 7 interactive charts      │
│  • Generate word cloud              │
└────┬────────────────────────────────┘
     │ 9. HTML charts
     ▼
┌─────────────────────────────────────┐
│      JSON Response                  │
│  • Stats                            │
│  • Charts                           │
│  • Insights                         │
│  • Examples                         │
└────┬────────────────────────────────┘
     │ 10. Send to frontend
     ▼
┌─────────────────────────────────────┐
│      JavaScript                     │
│  • Update DOM                       │
│  • Display charts                   │
│  • Show results                     │
└────┬────────────────────────────────┘
     │ 11. Rendered page
     ▼
┌─────────┐
│  USER   │
│ (Views) │
└─────────┘
```

---

## Component Interaction Flow

```
app.py (Flask Server)
    │
    ├─→ /upload route
    │   └─→ Validates CSV
    │       └─→ Saves to uploads/
    │
    ├─→ /analyze route
    │   │
    │   ├─→ preprocess.py
    │   │   └─→ AdvancedPreprocessor
    │   │       ├─→ clean_text()
    │   │       ├─→ tokenize_and_lemmatize()
    │   │       └─→ preprocess()
    │   │
    │   ├─→ sentiment_analysis.py
    │   │   └─→ AdvancedSentimentAnalyzer
    │   │       ├─→ textblob_sentiment()
    │   │       ├─→ vader_sentiment()
    │   │       ├─→ ensemble_sentiment()
    │   │       ├─→ detect_emotions()
    │   │       └─→ analyze_comprehensive()
    │   │
    │   ├─→ analytics.py
    │   │   └─→ AnalyticsEngine
    │   │       ├─→ calculate_statistics()
    │   │       ├─→ extract_keywords()
    │   │       ├─→ get_sentiment_examples()
    │   │       └─→ generate_insights()
    │   │
    │   └─→ visualize.py
    │       └─→ AdvancedVisualizer
    │           ├─→ create_sentiment_pie()
    │           ├─→ create_sentiment_bar()
    │           ├─→ create_confidence_distribution()
    │           ├─→ create_emotion_radar()
    │           ├─→ create_wordcloud()
    │           ├─→ create_subjectivity_scatter()
    │           └─→ create_top_keywords()
    │
    └─→ /download route
        └─→ Sends CSV report
```

---

## Technology Stack Details

```
┌─────────────────────────────────────────────────────────────┐
│                    FRONTEND LAYER                            │
├─────────────────────────────────────────────────────────────┤
│  HTML5          │  Structure and semantic markup            │
│  CSS3           │  Styling, gradients, animations           │
│  JavaScript     │  Real-time interactions, AJAX             │
│  Plotly.js      │  Interactive chart rendering              │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                    BACKEND LAYER                             │
├─────────────────────────────────────────────────────────────┤
│  Flask          │  Web framework, routing, API              │
│  Python 3.8+    │  Core programming language                │
│  Werkzeug       │  File upload handling                     │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                    NLP LAYER                                 │
├─────────────────────────────────────────────────────────────┤
│  NLTK           │  Tokenization, stopwords, lemmatization   │
│  TextBlob       │  Sentiment analysis (grammar-based)       │
│  VADER          │  Sentiment analysis (lexicon-based)       │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                    DATA LAYER                                │
├─────────────────────────────────────────────────────────────┤
│  Pandas         │  Data manipulation, CSV handling          │
│  NumPy          │  Numerical operations                     │
│  scikit-learn   │  TF-IDF, ML utilities                     │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                    VISUALIZATION LAYER                       │
├─────────────────────────────────────────────────────────────┤
│  Plotly         │  Interactive charts (7 types)             │
│  WordCloud      │  Word cloud generation                    │
└─────────────────────────────────────────────────────────────┘
```

---

## Request-Response Cycle

```
1. USER ACTION: Click "Choose File"
   └─→ Browser: Open file dialog
       └─→ User selects CSV file

2. USER ACTION: File selected
   └─→ JavaScript: Read file info
       └─→ Display file name and size

3. USER ACTION: Click "Start Analysis"
   └─→ JavaScript: Create FormData
       └─→ AJAX POST to /upload
           └─→ Flask: Receive file
               └─→ Validate format
                   └─→ Save to uploads/
                       └─→ Return JSON {success, filename, rows}

4. FRONTEND: Receive upload response
   └─→ JavaScript: Show progress bar
       └─→ AJAX GET to /analyze/<filename>
           └─→ Flask: Read CSV
               └─→ For each feedback:
                   ├─→ Preprocess text
                   ├─→ Analyze sentiment
                   ├─→ Detect emotions
                   └─→ Calculate metrics
               └─→ Generate analytics
               └─→ Create visualizations
               └─→ Return JSON {stats, charts, insights}

5. FRONTEND: Receive analysis response
   └─→ JavaScript: Parse JSON
       └─→ Update statistics cards
       └─→ Inject chart HTML
       └─→ Display insights
       └─→ Show examples
       └─→ Enable download button

6. USER ACTION: Click "Download Report"
   └─→ JavaScript: Navigate to /download/<filename>
       └─→ Flask: Send CSV file
           └─→ Browser: Download file
```

---

## Module Dependencies

```
app.py
  ├─→ Flask (web framework)
  ├─→ pandas (data handling)
  ├─→ src.preprocess.AdvancedPreprocessor
  ├─→ src.sentiment_analysis.AdvancedSentimentAnalyzer
  ├─→ src.visualize.AdvancedVisualizer
  └─→ src.analytics.AnalyticsEngine

src/preprocess.py
  ├─→ nltk.corpus.stopwords
  ├─→ nltk.tokenize.word_tokenize
  └─→ nltk.stem.WordNetLemmatizer

src/sentiment_analysis.py
  ├─→ textblob.TextBlob
  └─→ vaderSentiment.SentimentIntensityAnalyzer

src/visualize.py
  ├─→ plotly.graph_objects
  ├─→ plotly.express
  └─→ wordcloud.WordCloud

src/analytics.py
  ├─→ pandas
  ├─→ collections.Counter
  └─→ sklearn.feature_extraction.text.TfidfVectorizer
```

---

## File Structure with Purpose

```
Student_Sentiment_Analysis/
│
├── app.py                    # Main Flask application
├── main.py                   # CLI version (backward compatible)
├── demo.py                   # Demo script with output
├── setup.py                  # Automated installation
│
├── src/                      # Core modules
│   ├── preprocess.py         # Text cleaning & preprocessing
│   ├── sentiment_analysis.py # Multi-model sentiment engine
│   ├── visualize.py          # Interactive visualizations
│   └── analytics.py          # Statistics & insights
│
├── templates/                # HTML templates
│   └── index.html            # Main web interface
│
├── static/                   # Static assets
│   ├── css/
│   │   └── style.css         # Modern styling
│   └── js/
│       └── main.js           # Real-time interactions
│
├── data/                     # Sample data
│   └── feedback.csv          # 50 sample feedback entries
│
├── uploads/                  # User uploaded files (temporary)
├── reports/                  # Generated analysis reports
│
├── requirements.txt          # Python dependencies
├── .gitignore               # Git ignore rules
│
└── Documentation/            # Comprehensive docs
    ├── README.md             # Main documentation
    ├── QUICKSTART.md         # Quick setup guide
    ├── INSTALLATION.md       # Detailed installation
    ├── DOCUMENTATION.md      # Technical details
    ├── FEATURES.md           # Advanced features
    ├── PROJECT_SUMMARY.md    # Quick reference
    └── ARCHITECTURE.md       # This file
```

---

## Deployment Architecture (Future)

```
┌─────────────────────────────────────────────────────────────┐
│                    PRODUCTION DEPLOYMENT                     │
└─────────────────────────────────────────────────────────────┘

Option 1: Heroku
  ├─→ Git push to Heroku
  ├─→ Automatic build
  ├─→ Gunicorn WSGI server
  └─→ Public URL

Option 2: AWS
  ├─→ EC2 instance
  ├─→ Nginx reverse proxy
  ├─→ Gunicorn workers
  ├─→ S3 for file storage
  └─→ RDS for database (future)

Option 3: Docker
  ├─→ Dockerfile
  ├─→ Docker Compose
  ├─→ Container orchestration
  └─→ Deploy anywhere
```

---

## Security Considerations

```
Current Implementation:
  ✅ File type validation (.csv only)
  ✅ File size limit (16MB)
  ✅ Secure filename handling
  ✅ Input sanitization

Future Enhancements:
  ⚠️ User authentication
  ⚠️ Rate limiting
  ⚠️ HTTPS/SSL
  ⚠️ CSRF protection
  ⚠️ SQL injection prevention (if DB added)
```

---

## Performance Optimization

```
Current:
  • In-memory processing
  • Single-threaded
  • Synchronous analysis

Optimizations:
  • Batch processing
  • Multi-threading
  • Caching results
  • Database indexing
  • CDN for static files
  • Lazy loading charts
```

---

This architecture provides a solid foundation for a production-ready sentiment analysis system with clear separation of concerns and scalability options.
