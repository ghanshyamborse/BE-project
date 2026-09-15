"""
Prediction endpoints.
=====================
Trigger and view ML prediction outputs.
"""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from datetime import datetime, timezone
import os
import sys

from app.api.deps import get_current_user, get_government_user
from app.database import get_db
from app.models.prediction import CrowdPrediction, TrafficPrediction
from app.models.user import User
from app.schemas.prediction import CrowdPredictionResponse, TrafficPredictionResponse

router = APIRouter()

# Try to import ML models
try:
    import joblib
    import pandas as pd
    
    # Paths relative to this file
    PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
    TRAFFIC_MODEL_PATH = os.path.join(PROJECT_ROOT, "ml/models/traffic_model.joblib")
    CROWD_MODEL_PATH = os.path.join(PROJECT_ROOT, "ml/models/crowd_model.joblib")
    
except ImportError:
    pass


@router.post("/traffic/predict", response_model=TrafficPredictionResponse)
def trigger_traffic_prediction(
    location_id: int,
    db: Session = Depends(get_db),
    _user: User = Depends(get_government_user),
):
    """Trigger a new traffic congestion prediction using the XGBoost model."""
    try:
        model = joblib.load(TRAFFIC_MODEL_PATH)
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Failed to load traffic model: {e}")
         
    # In a real scenario, fetch real features from recent ITME analyses and Weather DB
    # For now, we mock the feature vector
    features = pd.DataFrame([{
        "vehicle_count": 120,
        "vehicle_density": 0.8,
        "hour_of_day": datetime.now().hour,
        "day_of_week": datetime.now().weekday(),
        "temperature": 28.5,
        "precipitation": 0.0
    }])
    
    import xgboost as xgb
    dtest = xgb.DMatrix(features)
    preds = model.predict(dtest)
    
    # Map back to string
    reverse_map = {0: "low", 1: "moderate", 2: "high"}
    pred_level = reverse_map.get(int(preds[0]), "unknown")
    
    # Save to DB
    prediction = TrafficPrediction(
        location_id=location_id,
        predicted_for=datetime.now(timezone.utc), # predict for next hour usually, but we use now for simplicity
        predicted_level=pred_level,
        confidence=0.85, # Mock confidence
        features_used=features.to_dict(orient="records")[0],
        model_version="xgboost_v1"
    )
    db.add(prediction)
    db.commit()
    db.refresh(prediction)
    
    return prediction


@router.post("/crowd/predict", response_model=CrowdPredictionResponse)
def trigger_crowd_prediction(
    location_id: int,
    db: Session = Depends(get_db),
    _user: User = Depends(get_government_user),
):
    """Trigger a new crowd prediction using the Random Forest model."""
    try:
        model = joblib.load(CROWD_MODEL_PATH)
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Failed to load crowd model: {e}")
         
    # Mock features
    features = pd.DataFrame([{
        "person_count": 450,
        "crowd_density": 0.6,
        "growth_rate": 5.2,
        "hour_of_day": datetime.now().hour,
        "is_weekend": 1 if datetime.now().weekday() >= 5 else 0,
        "event_active": 0
    }])
    
    preds = model.predict(features)
    pred_level = preds[0]
    
    # Rule based risk mapping
    risk = "low"
    if pred_level == "high":
        risk = "moderate"
    
    prediction = CrowdPrediction(
        location_id=location_id,
        predicted_for=datetime.now(timezone.utc),
        predicted_level=pred_level,
        risk_level=risk,
        confidence=0.78,
        features_used=features.to_dict(orient="records")[0],
        model_version="rf_v1"
    )
    db.add(prediction)
    db.commit()
    db.refresh(prediction)
    
    return prediction


@router.get("/traffic", response_model=list[TrafficPredictionResponse])
def list_traffic_predictions(
    skip: int = 0,
    limit: int = 100,
    location_id: int | None = Query(None, description="Filter by location"),
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """List traffic predictions."""
    query = db.query(TrafficPrediction)
    if location_id:
        query = query.filter(TrafficPrediction.location_id == location_id)
    
    return query.order_by(TrafficPrediction.predicted_for.desc()).offset(skip).limit(limit).all()


@router.get("/traffic/{prediction_id}", response_model=TrafficPredictionResponse)
def get_traffic_prediction(
    prediction_id: int,
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """Get a specific traffic prediction by ID."""
    prediction = db.query(TrafficPrediction).filter(TrafficPrediction.id == prediction_id).first()
    if not prediction:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Traffic prediction not found.")
    return prediction


@router.get("/crowd", response_model=list[CrowdPredictionResponse])
def list_crowd_predictions(
    skip: int = 0,
    limit: int = 100,
    location_id: int | None = Query(None, description="Filter by location"),
    event_id: int | None = Query(None, description="Filter by event"),
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """List crowd predictions."""
    query = db.query(CrowdPrediction)
    if location_id:
        query = query.filter(CrowdPrediction.location_id == location_id)
    if event_id:
        query = query.filter(CrowdPrediction.event_id == event_id)
    
    return query.order_by(CrowdPrediction.predicted_for.desc()).offset(skip).limit(limit).all()


@router.get("/crowd/{prediction_id}", response_model=CrowdPredictionResponse)
def get_crowd_prediction(
    prediction_id: int,
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """Get a specific crowd prediction by ID."""
    prediction = db.query(CrowdPrediction).filter(CrowdPrediction.id == prediction_id).first()
    if not prediction:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Crowd prediction not found.")
    return prediction
