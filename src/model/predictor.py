"""
MediMind AI Prediction Module

This script contains the AI model for predicting medication adherence.
"""
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

class MedicationAdherencePredictor:
    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.features = [
            'age', 'gender', 'medication_type', 'dosage', 
            'time_since_prescription', 'previous_adherence'
        ]
        self.target = 'adherence'
    
    def load_data(self, data_path):
        """Load and preprocess the medication data."""
        try:
            self.data = pd.read_csv(data_path)
            # Preprocessing steps would go here
            return True
        except Exception as e:
            print(f"Error loading data: {e}")
            return False
    
    def train(self):
        """Train the prediction model."""
        if not hasattr(self, 'data'):
            print("No data loaded. Please load data first.")
            return False
        
        try:
            X = self.data[self.features]
            y = self.data[self.target]
            
            # Convert categorical variables to numerical
            X = pd.get_dummies(X)
            
            # Split data
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.2, random_state=42
            )
            
            # Train model
            self.model.fit(X_train, y_train)
            
            # Evaluate
            y_pred = self.model.predict(X_test)
            accuracy = accuracy_score(y_test, y_pred)
            print(f"Model trained with accuracy: {accuracy:.2f}")
            return True
            
        except Exception as e:
            print(f"Error during training: {e}")
            return False
    
    def predict(self, patient_data):
        """Predict medication adherence for a patient."""
        try:
            # Convert input to DataFrame and preprocess
            patient_df = pd.DataFrame([patient_data])
            patient_processed = pd.get_dummies(patient_df)
            
            # Ensure all training features are present
            for feature in self.features:
                if feature not in patient_processed.columns:
                    patient_processed[feature] = 0
            
            # Make prediction
            prediction = self.model.predict_proba(patient_processed)[0]
            return {
                'probability_of_adherence': float(prediction[1]),
                'prediction': int(prediction[1] > 0.5)
            }
            
        except Exception as e:
            print(f"Prediction error: {e}")
            return None

# Example usage
if __name__ == "__main__":
    # Initialize predictor
    predictor = MedicationAdherencePredictor()
    
    # Load and prepare data
    if predictor.load_data('data/medication_data.csv'):
        # Train the model
        if predictor.train():
            # Example prediction
            patient_example = {
                'age': 45,
                'gender': 'female',
                'medication_type': 'statin',
                'dosage': 'medium',
                'time_since_prescription': 30,
                'previous_adherence': 0.85
            }
            
            result = predictor.predict(patient_example)
            print(f"Prediction result: {result}")
