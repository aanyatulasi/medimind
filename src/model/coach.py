import numpy as np
import joblib
import os
from .predictor import MedicationAdherencePredictor

# Initialize the predictor
predictor = MedicationAdherencePredictor()

# Load the model and data
data_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'logs.csv')
predictor.load_and_prepare_data(data_path)
predictor.train()

def predict_adherence(day, mood, energy):
    """
    Predict medication adherence and provide a friendly message.
    
    Args:
        day: Day of the week (0-6, where 0 is Monday)
        mood: Mood level (0-4, where 0 is worst, 4 is best)
        energy: Energy level (1-10)
        
    Returns:
        str: A friendly message with emoji and advice
    """
    try:
        # Map day index to day name for the predictor
        days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
        day_name = days[day % 7]
        
        # Map mood index to mood name (assuming this matches the training data)
        moods = ['stressed', 'tired', 'neutral', 'happy', 'energized']
        mood_name = moods[min(max(0, mood), 4)]
        
        # Get prediction
        result = predictor.predict_next_dose(day_name, mood_name, energy)
        
        if result is None:
            return "❓ Unable to make a prediction. Please check your inputs."
            
        prob = result['probability']
        
        if prob < 0.6:
            return "⚠️ High chance of skipping. Try setting an alarm 10 mins early!"
        elif prob < 0.8:
            return "🕐 Slight risk — stay consistent, small steps build health."
        else:
            return "✅ Excellent routine! Keep building that streak!"
            
    except Exception as e:
        return f"❌ Error: {str(e)}"
