"""
Traffic Model Trainer.
======================
Trains an XGBoost classifier for traffic congestion prediction.
"""

import logging
from pathlib import Path

import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import xgboost as xgb

logger = logging.getLogger(__name__)

class TrafficTrainer:
    """Trains the traffic congestion prediction model."""

    def __init__(self, data_path: str, model_save_path: str):
        self.data_path = Path(data_path)
        self.model_save_path = Path(model_save_path)
        
        # XGBoost parameters (can be tuned)
        self.params = {
            "objective": "multi:softmax",
            "num_class": 3,
            "max_depth": 6,
            "eta": 0.1,
            "eval_metric": "mlogloss",
        }
        
        # Label mapping
        self.label_map = {"low": 0, "moderate": 1, "high": 2}
        self.reverse_label_map = {0: "low", 1: "moderate", 2: "high"}

    def load_and_preprocess_data(self) -> tuple:
        """Load CSV data and preprocess."""
        logger.info(f"Loading data from {self.data_path}")
        if not self.data_path.exists():
             raise FileNotFoundError(f"Data file not found: {self.data_path}")
             
        df = pd.read_csv(self.data_path)
        
        # Feature Engineering (basic example)
        # Expected features: vehicle_count, vehicle_density, hour_of_day, day_of_week, temperature, precipitation
        features = ["vehicle_count", "vehicle_density", "hour_of_day", "day_of_week", "temperature", "precipitation"]
        
        X = df[features]
        # Encode target variable
        y = df["congestion_level"].map(self.label_map)
        
        return train_test_split(X, y, test_size=0.2, random_state=42)

    def train(self):
        """Train the model and save it."""
        X_train, X_test, y_train, y_test = self.load_and_preprocess_data()
        
        logger.info("Training XGBoost model...")
        dtrain = xgb.DMatrix(X_train, label=y_train)
        dtest = xgb.DMatrix(X_test, label=y_test)
        
        evals = [(dtrain, "train"), (dtest, "eval")]
        
        model = xgb.train(
            self.params,
            dtrain,
            num_boost_round=100,
            evals=evals,
            early_stopping_rounds=10,
            verbose_eval=False
        )
        
        # Evaluate
        logger.info("Evaluating model...")
        preds = model.predict(dtest)
        acc = accuracy_score(y_test, preds)
        logger.info(f"Accuracy: {acc:.4f}")
        logger.info("\nClassification Report:\n" + classification_report(y_test, preds, target_names=["low", "moderate", "high"]))
        
        # Save model
        self.model_save_path.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(model, self.model_save_path)
        logger.info(f"Model saved to {self.model_save_path}")
        
        return model

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    trainer = TrafficTrainer(
        data_path="data/datasets/historical_traffic.csv",
        model_save_path="ml/models/traffic_model.joblib"
    )
    trainer.train()
