"""
Crowd Model Trainer.
====================
Trains a Random Forest classifier for crowd condition prediction.
"""

import logging
from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

logger = logging.getLogger(__name__)

class CrowdTrainer:
    """Trains the crowd condition prediction model."""

    def __init__(self, data_path: str, model_save_path: str):
        self.data_path = Path(data_path)
        self.model_save_path = Path(model_save_path)
        
        # Random Forest parameters
        self.model = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42
        )

    def load_and_preprocess_data(self) -> tuple:
        """Load CSV data and preprocess."""
        logger.info(f"Loading data from {self.data_path}")
        if not self.data_path.exists():
             raise FileNotFoundError(f"Data file not found: {self.data_path}")
             
        df = pd.read_csv(self.data_path)
        
        # Features: person_count, crowd_density, growth_rate, hour_of_day, is_weekend, event_active
        features = ["person_count", "crowd_density", "growth_rate", "hour_of_day", "is_weekend", "event_active"]
        
        X = df[features]
        y = df["crowd_level"] # Expecting 'normal', 'moderate', 'high'
        
        return train_test_split(X, y, test_size=0.2, random_state=42)

    def train(self):
        """Train the model and save it."""
        X_train, X_test, y_train, y_test = self.load_and_preprocess_data()
        
        logger.info("Training Random Forest model...")
        self.model.fit(X_train, y_train)
        
        # Evaluate
        logger.info("Evaluating model...")
        preds = self.model.predict(X_test)
        acc = accuracy_score(y_test, preds)
        logger.info(f"Accuracy: {acc:.4f}")
        logger.info("\nClassification Report:\n" + classification_report(y_test, preds))
        
        # Save model
        self.model_save_path.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(self.model, self.model_save_path)
        logger.info(f"Model saved to {self.model_save_path}")
        
        return self.model

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    trainer = CrowdTrainer(
        data_path="data/datasets/historical_crowd.csv",
        model_save_path="ml/models/crowd_model.joblib"
    )
    trainer.train()
