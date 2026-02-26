import subprocess
import sys
import nltk

def install_requirements():
    print("📦 Installing required packages...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    print("✅ Packages installed successfully!\n")

def download_nltk_data():
    print("📚 Downloading NLTK data...")
    nltk.download('punkt', quiet=True)
    nltk.download('stopwords', quiet=True)
    nltk.download('wordnet', quiet=True)
    nltk.download('averaged_perceptron_tagger', quiet=True)
    print("✅ NLTK data downloaded successfully!\n")

def create_directories():
    import os
    print("📁 Creating necessary directories...")
    os.makedirs('uploads', exist_ok=True)
    os.makedirs('reports', exist_ok=True)
    print("✅ Directories created successfully!\n")

def main():
    print("=" * 60)
    print("🎓 Advanced Student Sentiment Analysis - Setup")
    print("=" * 60)
    print()
    
    try:
        install_requirements()
        download_nltk_data()
        create_directories()
        
        print("=" * 60)
        print("✅ Setup completed successfully!")
        print("=" * 60)
        print()
        print("🚀 To start the application, run:")
        print("   python app.py")
        print()
        print("🌐 Then open your browser and go to:")
        print("   http://localhost:5000")
        print()
        
    except Exception as e:
        print(f"❌ Setup failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
