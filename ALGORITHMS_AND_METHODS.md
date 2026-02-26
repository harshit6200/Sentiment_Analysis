# Algorithms and Methods Used in Student Sentiment Analysis Project

## 1. Natural Language Processing (NLP) Algorithms

### 1.1 Text Preprocessing
- **Tokenization** - Splitting text into individual words/tokens using NLTK
- **Lemmatization** - Converting words to base form using WordNetLemmatizer
- **Stopword Removal** - Filtering common words using NLTK stopwords corpus
- **Text Normalization** - Lowercase conversion, special character removal

### 1.2 Sentiment Analysis Models
- **TextBlob Sentiment Analyzer** - Lexicon-based sentiment analysis with polarity scoring
- **VADER (Valence Aware Dictionary and sEntiment Reasoner)** - Rule-based sentiment analysis optimized for social media text
- **Custom Ensemble Method** - Weighted combination of TextBlob and VADER scores

### 1.3 Feature Extraction
- **TF-IDF (Term Frequency-Inverse Document Frequency)** - Text vectorization for keyword extraction
- **Bag of Words** - Word frequency counting for keyword analysis

## 2. Machine Learning Algorithms

### 2.1 Clustering (in scalable_analyzer.py)
- **K-Means Clustering** - Grouping similar feedback into clusters
- **Silhouette Score** - Cluster quality evaluation

### 2.2 Dimensionality Reduction & Topic Modeling
- **PCA (Principal Component Analysis)** - Feature reduction for large datasets by finding principal components
- **LDA (Latent Dirichlet Allocation)** - Probabilistic topic modeling algorithm for discovering hidden topics in feedback

## 3. Statistical Methods

### 3.1 Descriptive Statistics
- **Mean, Median, Mode** - Central tendency measures
- **Standard Deviation** - Variability measurement
- **Quartiles (Q1, Q3)** - Distribution analysis
- **Skewness and Kurtosis** - Distribution shape analysis

### 3.2 Correlation Analysis
- **Pearson Correlation** - Linear relationship between features
- **Correlation Matrix** - Multi-feature relationship analysis

### 3.3 Outlier Detection
- **IQR (Interquartile Range) Method** - Statistical outlier identification
- **Z-Score Method** - Standard deviation-based outlier detection

## 4. Linguistic Rule-Based Methods

### 4.1 Sentiment Modifiers
- **Negation Handling** - Detecting "not", "never", "no" patterns
- **Intensifier Detection** - Identifying "very", "extremely", "absolutely"
- **Diminisher Detection** - Recognizing "slightly", "somewhat", "fairly"
- **Punctuation Analysis** - Exclamation and question mark impact

### 4.2 Emotion Detection
- **Keyword Matching** - Rule-based emotion classification (Joy, Anger, Sadness, Fear, Surprise)
- **Weighted Emotion Scoring** - Assigning importance to emotion keywords

## 5. Ensemble Methods

### 5.1 Weighted Averaging
- **Adaptive Weight Assignment** - Dynamic weights based on text length
- **Score Normalization** - Scaling scores to [-1, 1] range
- **Confidence Calculation** - Absolute value of sentiment score

## 6. Data Processing Algorithms

### 6.1 Batch Processing
- **Multi-threading** - Parallel processing using ThreadPoolExecutor
- **Batch Analysis** - Processing data in configurable batch sizes
- **Caching** - LRU cache for repeated text analysis

### 6.2 Data Validation
- **CSV Parsing** - Pandas DataFrame operations
- **Column Auto-detection** - Heuristic-based feedback column identification
- **Data Cleaning** - Null value handling, duplicate removal

## 7. Visualization Algorithms

### 7.1 Chart Generation (Plotly)
- **Pie Charts** - Sentiment distribution visualization
- **Bar Charts** - Comparative sentiment analysis
- **Radar Charts** - Multi-dimensional emotion display
- **Scatter Plots** - Confidence vs subjectivity correlation
- **Histograms** - Distribution analysis
- **Heatmaps** - Correlation matrix visualization

### 7.2 Word Cloud Generation
- **Frequency-based Word Sizing** - Visual representation of keyword importance
- **Color Mapping** - Sentiment-based color assignment

## 8. Web Technologies & Frameworks

### 8.1 Backend
- **Flask** - Python web framework for routing and API endpoints
- **RESTful API** - JSON-based data exchange
- **File Upload Handling** - Werkzeug secure filename processing

### 8.2 Frontend
- **AJAX/Fetch API** - Asynchronous data loading
- **DOM Manipulation** - Dynamic content rendering
- **Event Handling** - User interaction processing

## 9. Insight Generation Algorithms

### 9.1 Pattern Recognition
- **Threshold-based Classification** - Sentiment level determination
- **Trend Analysis** - Sentiment patterns by text length and subjectivity
- **Segmentation** - High/low confidence grouping

### 9.2 Recommendation Engine
- **Rule-based Recommendations** - Teaching strategy suggestions
- **Priority Assignment** - Action item prioritization
- **Impact Assessment** - Strength and concern evaluation

## 10. Performance Optimization

### 10.1 Caching Strategies
- **LRU Cache** - Least Recently Used caching for repeated analysis
- **Hash-based Lookup** - MD5 hashing for text identification
- **Result Memoization** - Storing computed results

### 10.2 Scalability Features
- **Batch Processing** - Handling large datasets efficiently
- **Memory Management** - Configurable cache sizes
- **Progressive Loading** - Incremental result display

## 11. Quality Assessment Methods

### 11.1 Data Quality Metrics
- **Completeness Ratio** - Missing value assessment
- **Balance Detection** - Class distribution analysis
- **Confidence Distribution** - Prediction reliability measurement

### 11.2 Text Quality Indicators
- **Length Statistics** - Average, min, max text length
- **Vocabulary Diversity** - Unique word counting
- **Sentence Complexity** - Punctuation-based analysis

## Summary of Key Algorithms by Category

**Core NLP**: TextBlob, VADER, TF-IDF, Tokenization, Lemmatization
**Machine Learning**: K-Means, PCA, LDA
**Statistics**: Correlation, IQR, Z-Score, Descriptive Stats
**Ensemble**: Weighted Averaging, Score Normalization
**Optimization**: Multi-threading, Caching, Batch Processing
**Visualization**: Plotly Charts, Word Cloud
**Web**: Flask, RESTful API, AJAX

## Technical Stack Summary

- **Python Libraries**: NLTK, TextBlob, VADER, scikit-learn, pandas, numpy, scipy
- **Visualization**: Plotly, WordCloud
- **Web Framework**: Flask
- **Frontend**: JavaScript (ES6), HTML5, CSS3
- **Data Processing**: Pandas, NumPy

---

**Note**: This project uses primarily lexicon-based and rule-based NLP methods rather than deep learning models. The ensemble approach combines multiple heuristic techniques for improved accuracy without requiring large training datasets.
