"""
Synthetic Data Generator.
=========================
Generates realistic historical data for testing the ML models.
"""

import csv
import random
from datetime import datetime, timedelta
from pathlib import Path


def generate_traffic_data(output_path: str, num_records: int = 1000):
    """Generate synthetic traffic data."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "timestamp", "location_id", "vehicle_count", "vehicle_density", 
            "hour_of_day", "day_of_week", "temperature", "precipitation", "congestion_level"
        ])
        
        start_time = datetime(2025, 1, 1)
        
        for i in range(num_records):
            current_time = start_time + timedelta(hours=i)
            hour = current_time.hour
            day = current_time.weekday()
            
            # Simulate rush hour logic
            is_rush_hour = (8 <= hour <= 10) or (17 <= hour <= 19)
            
            if is_rush_hour and day < 5:
                count = random.randint(100, 250)
                level = random.choices(["moderate", "high"], weights=[0.4, 0.6])[0]
            else:
                count = random.randint(10, 80)
                level = random.choices(["low", "moderate"], weights=[0.8, 0.2])[0]
                
            density = count / 1000.0 * 10.0 # arbitrary scaling
            
            writer.writerow([
                current_time.isoformat(),
                random.randint(1, 10),
                count,
                round(density, 2),
                hour,
                day,
                round(random.uniform(20.0, 35.0), 1),
                round(random.uniform(0.0, 5.0), 1),
                level
            ])
            
    print(f"Generated {num_records} traffic records at {output_path}")

def generate_crowd_data(output_path: str, num_records: int = 1000):
    """Generate synthetic crowd data."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "timestamp", "location_id", "person_count", "crowd_density", 
            "growth_rate", "hour_of_day", "is_weekend", "event_active", "crowd_level"
        ])
        
        start_time = datetime(2025, 1, 1)
        
        for i in range(num_records):
            current_time = start_time + timedelta(hours=i)
            hour = current_time.hour
            is_weekend = 1 if current_time.weekday() >= 5 else 0
            
            # Simulate events (10% chance)
            event_active = 1 if random.random() < 0.1 else 0
            
            if event_active:
                count = random.randint(500, 1500)
                level = random.choices(["moderate", "high"], weights=[0.3, 0.7])[0]
                growth = random.uniform(5.0, 20.0)
            elif is_weekend and (16 <= hour <= 21):
                count = random.randint(200, 600)
                level = random.choices(["normal", "moderate"], weights=[0.4, 0.6])[0]
                growth = random.uniform(1.0, 5.0)
            else:
                count = random.randint(20, 150)
                level = "normal"
                growth = random.uniform(-2.0, 2.0)
                
            density = count / 500.0 # arbitrary scaling
            
            writer.writerow([
                current_time.isoformat(),
                random.randint(1, 10),
                count,
                round(density, 2),
                round(growth, 2),
                hour,
                is_weekend,
                event_active,
                level
            ])
            
    print(f"Generated {num_records} crowd records at {output_path}")

if __name__ == "__main__":
    generate_traffic_data("data/datasets/historical_traffic.csv", 2000)
    generate_crowd_data("data/datasets/historical_crowd.csv", 2000)
