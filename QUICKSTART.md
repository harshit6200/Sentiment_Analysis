# 🚀 Quick Start Guide

## Installation (One Command)

```bash
python setup.py
```

This will:
- Install all required packages
- Download NLTK data
- Create necessary directories

## Run the Application

```bash
python app.py
```

## Access the Web Interface

Open your browser and go to: **http://localhost:5000**

## How to Use

1. **Upload CSV File**
   - Click "Choose File" button
   - Select a CSV file with a "feedback" column
   - Click "Start Analysis"

2. **View Results**
   - Real-time sentiment analysis
   - Interactive charts and visualizations
   - Statistical insights
   - Sample feedback examples

3. **Download Report**
   - Click "Download Report" to get CSV with analysis results

## Sample CSV Format

Your CSV file should look like this:

```csv
feedback
The professor is excellent and explains concepts clearly.
Terrible experience. Very disappointed with the course.
Average class. Nothing special.
```

## Troubleshooting

**Problem**: Module not found error
**Solution**: Run `python setup.py` again

**Problem**: Port 5000 already in use
**Solution**: Edit `app.py` and change port to 5001

**Problem**: CSV upload fails
**Solution**: Ensure your CSV has a column named "feedback"

## Need Help?

Check the full README.md for detailed documentation and advanced features.
