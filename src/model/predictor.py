"""
MediMind AI Prediction Module

This script contains the AI model for predicting medication adherence.
"""
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

class MedicationAdherencePredictor:
    def __init__(self):
        self.model = LogisticRegression(random_state=42)
        self.le_day = LabelEncoder()
        self.le_mood = LabelEncoder()
    
    def load_and_prepare_data(self, data_path):
        """Load and preprocess the medication data."""
        try:
            # Load the data
            df = pd.read_csv(data_path)
            
            # Encode categorical variables
            df['Day'] = self.le_day.fit_transform(df['Day'])
            df['Mood'] = self.le_mood.fit_transform(df['Mood'])
            
            # Prepare features and target
            # We'll predict if the next dose will be missed based on current state
            # So we shift the 'Taken' column to predict the next day's value
            df['NextTaken'] = df['Taken'].shift(-1)
            df = df.dropna()  # Remove the last row which will have NaN for NextTaken
            
            self.X = df[['Day', 'Mood', 'Energy']]
            self.y = df['NextTaken'].astype(int)
            
            return True
            
        except Exception as e:
            print(f"Error loading and preparing data: {e}")
            return False
    
    def train(self):
        """Train the prediction model."""
        try:
            # Split data
            X_train, X_test, y_train, y_test = train_test_split(
                self.X, self.y, test_size=0.2, random_state=42
            )
            
            # Train model
            self.model.fit(X_train, y_train)
            
            # Evaluate
            train_accuracy = self.model.score(X_train, y_train)
            test_accuracy = self.model.score(X_test, y_test)
            
            print(f"Training Accuracy: {train_accuracy*100:.2f}%")
            print(f"Test Accuracy: {test_accuracy*100:.2f}%")
            
            return True
            
        except Exception as e:
            print(f"Error during training: {e}")
            return False
    
    def predict_next_dose(self, day, mood, energy):
        """Predict if the next dose will be taken.
        
        Args:
            day: Day of the week (e.g., 'Mon', 'Tue', etc.)
            mood: Current mood
            energy: Energy level (1-10)
            
        Returns:
            Dictionary with prediction and probability
        """
        try:
            # Encode the input
            day_encoded = self.le_day.transform([day])[0]
            mood_encoded = self.le_mood.transform([mood])[0]
            
            # Make prediction
            X = np.array([[day_encoded, mood_encoded, energy]])
            proba = self.model.predict_proba(X)[0]
            prediction = self.model.predict(X)[0]
            
            return {
                'will_take_medication': bool(prediction),
                'probability': float(proba[1]),  # Probability of taking the medication
                'day': day,
                'mood': mood,
                'energy': energy
            }
            
        except Exception as e:
            print(f"Prediction error: {e}")
            return None

# Example usage
if __name__ == "__main__":
    # Initialize predictor
    predictor = MedicationAdherencePredictor()
    
    # Load and prepare data
    import os
    data_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'logs.csv')
    if predictor.load_and_prepare_data(data_path):
        # Train the model
        if predictor.train():
            # Example prediction
            example_day = 'Mon'
            example_mood = 'tired'
            example_energy = 4
            
            result = predictor.predict_next_dose(example_day, example_mood, example_energy)
            print("\nExample Prediction:")
            print(f"For {example_day}, mood: {example_mood}, energy: {example_energy}")
            print(f"Will take next dose: {result['will_take_medication']} (confidence: {result['probability']*100:.1f}%)")
