import pandas as pd
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import numpy as np

class AccuracyEvaluator:
    """Evaluate sentiment analysis accuracy against ground truth labels"""
    
    def __init__(self):
        self.results = {}
    
    def calculate_accuracy(self, predictions, ground_truth):
        """
        Calculate accuracy metrics
        
        Args:
            predictions: List of predicted sentiments
            ground_truth: List of actual sentiments (human-labeled)
        
        Returns:
            Dictionary with accuracy metrics
        """
        # Basic accuracy
        accuracy = accuracy_score(ground_truth, predictions)
        
        # Confusion matrix
        cm = confusion_matrix(ground_truth, predictions, labels=['Positive', 'Negative', 'Neutral'])
        
        # Extract TP, TN, FP, FN for binary classification
        # For multi-class, we calculate per-class metrics
        
        # Classification report
        report = classification_report(ground_truth, predictions, output_dict=True)
        
        self.results = {
            'accuracy': accuracy * 100,
            'total_predictions': len(predictions),
            'correct_predictions': int(accuracy * len(predictions)),
            'incorrect_predictions': len(predictions) - int(accuracy * len(predictions)),
            'confusion_matrix': cm.tolist(),
            'classification_report': report
        }
        
        return self.results
    
    def evaluate_from_csv(self, csv_path, predicted_col='sentiment', actual_col='actual_sentiment'):
        """
        Evaluate accuracy from CSV file with predictions and ground truth
        
        Args:
            csv_path: Path to CSV file
            predicted_col: Column name for predictions
            actual_col: Column name for ground truth labels
        """
        df = pd.read_csv(csv_path)
        
        if actual_col not in df.columns:
            raise ValueError(f"Ground truth column '{actual_col}' not found in CSV")
        
        predictions = df[predicted_col].tolist()
        ground_truth = df[actual_col].tolist()
        
        return self.calculate_accuracy(predictions, ground_truth)
    
    def print_results(self):
        """Print formatted accuracy results"""
        if not self.results:
            print("No results available. Run calculate_accuracy first.")
            return
        
        print("\n" + "="*60)
        print("SENTIMENT ANALYSIS ACCURACY EVALUATION")
        print("="*60)
        
        print(f"\nOverall Accuracy: {self.results['accuracy']:.2f}%")
        print(f"Total Predictions: {self.results['total_predictions']}")
        print(f"Correct Predictions: {self.results['correct_predictions']}")
        print(f"Incorrect Predictions: {self.results['incorrect_predictions']}")
        
        print("\n" + "-"*60)
        print("CONFUSION MATRIX")
        print("-"*60)
        print("                Predicted")
        print("              Pos   Neg   Neu")
        labels = ['Positive', 'Negative', 'Neutral']
        cm = self.results['confusion_matrix']
        for i, label in enumerate(labels):
            print(f"Actual {label:8s}  {cm[i][0]:3d}   {cm[i][1]:3d}   {cm[i][2]:3d}")
        
        print("\n" + "-"*60)
        print("PER-CLASS METRICS")
        print("-"*60)
        report = self.results['classification_report']
        print(f"{'Class':<12} {'Precision':<12} {'Recall':<12} {'F1-Score':<12}")
        print("-"*60)
        for sentiment in ['Positive', 'Negative', 'Neutral']:
            if sentiment in report:
                metrics = report[sentiment]
                print(f"{sentiment:<12} {metrics['precision']*100:>10.2f}%  {metrics['recall']*100:>10.2f}%  {metrics['f1-score']*100:>10.2f}%")
        
        print("="*60 + "\n")
