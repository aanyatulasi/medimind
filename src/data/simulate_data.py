import pandas as pd
import random
from datetime import datetime, timedelta

# Set random seed for reproducibility
random.seed(42)

# Generate date range for the last 30 days
end_date = datetime.now()
start_date = end_date - timedelta(days=29)  # 30 days total

days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
moods = ['happy', 'neutral', 'tired', 'stressed', 'energized', 'anxious']

# Generate time slots for each day (morning and evening)
time_slots = ['08:00', '20:00']

data = []
current_date = start_date

for _ in range(30):
    day_of_week = current_date.weekday()  # 0=Monday, 6=Sunday
    day_name = days[day_of_week]
    
    for time_slot in time_slots:
        # Slightly vary the time (up to 2 hours)
        hour, minute = map(int, time_slot.split(':'))
        random_minute = random.randint(0, 59)
        random_hour = hour + random.choice([-1, 0, 1])
        
        # Ensure time stays within reasonable bounds
        random_hour = max(6, min(22, random_hour))
        
        # Format time
        time_str = f"{random_hour:02d}:{random_minute:02d}"
        
        # Generate mood and energy
        mood = random.choices(
            moods,
            weights=[0.25, 0.3, 0.15, 0.15, 0.1, 0.05],
            k=1
        )[0]
        
        # Energy level based on mood
        if mood == 'energized':
            energy = random.randint(7, 10)
        elif mood in ['tired', 'stressed', 'anxious']:
            energy = random.randint(3, 6)
        else:
            energy = random.randint(5, 8)
        
        # Higher chance of taking medication in the morning
        if time_slot == '08:00':
            taken = random.choices([1, 0], weights=[0.9, 0.1], k=1)[0]
        else:
            taken = random.choices([1, 0], weights=[0.7, 0.3], k=1)[0]
        
        data.append([
            day_name,
            time_str,
            mood,
            energy,
            taken
        ])
    
    current_date += timedelta(days=1)

# Create DataFrame and save to CSV
df = pd.DataFrame(data, columns=['Day', 'Time', 'Mood', 'Energy', 'Taken'])
df.to_csv('src/data/logs.csv', index=False)
print("Dataset generated successfully with", len(df), "entries.")
