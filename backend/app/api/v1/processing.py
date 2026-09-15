"""
Video processing endpoints.
============================
Trigger the AI pipeline to process recorded CCTV video sources.
Uses FastAPI BackgroundTasks for non-blocking execution.
"""

import os
import sys
import logging
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks, status
from sqlalchemy.orm import Session

from app.database import get_db, SessionLocal
from app.models.cctv_source import CCTVSource
from app.models.traffic import TrafficRecord
from app.models.crowd import CrowdRecord
from app.api.deps import get_current_user, get_government_user
from app.models.user import User

# Add project root to sys.path so ai_engine can be imported
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from ai_engine.pipeline import AIPipeline
from ai_engine.itme.traffic_feature_extractor import TrafficFeatureExtractor
from ai_engine.itme.traffic_analyser import TrafficAnalyser
from ai_engine.ipsme.crowd_feature_extractor import CrowdFeatureExtractor
from ai_engine.ipsme.crowd_analyser import CrowdAnalyser
from ai_engine.ipsme.risk_estimator import RiskEstimator

logger = logging.getLogger(__name__)
router = APIRouter()


def _process_video_task(cctv_id: int):
    """
    Background task: run the shared AI pipeline on a recorded video,
    then route results to the appropriate domain engine (ITME or IPSME)
    and save records to the database.

    Note: Uses its own DB session because BackgroundTasks run outside
    the request lifecycle.
    """
    db = SessionLocal()
    try:
        cctv = db.query(CCTVSource).filter(CCTVSource.id == cctv_id).first()
        if not cctv:
            logger.error(f"CCTV source {cctv_id} not found.")
            return

        # Resolve video path relative to project root
        video_path = os.path.join(PROJECT_ROOT, cctv.video_path)
        if not os.path.exists(video_path):
            logger.warning(f"Video file not found: {video_path}. Skipping processing.")
            return

        # -------------------------------------------------------
        # Shared CV Pipeline: OpenCV → Preprocessing → YOLOv11 → ByteTrack
        # -------------------------------------------------------
        pipeline = AIPipeline(model_path="yolo11n.pt", target_fps=2)

        frame_features = []

        # -------------------------------------------------------
        # Domain-specific routing after shared CV processing
        # -------------------------------------------------------
        if cctv.domain == "traffic":
            # ITME: Traffic Feature Extraction + Analysis
            extractor = TrafficFeatureExtractor()
            analyser = TrafficAnalyser()

            def frame_callback(frame_idx, detections):
                features = extractor.extract_features(detections)
                frame_features.append(features)

            summary = pipeline.process_video(video_path, frame_callback)

            if frame_features:
                agg_features = extractor.aggregate_features(frame_features)
                analysis_result = analyser.analyse(agg_features)

                record = TrafficRecord(
                    cctv_source_id=cctv.id,
                    location_id=cctv.location_id,
                    recorded_at=datetime.now(timezone.utc),
                    vehicle_count=analysis_result.get("vehicle_count", 0),
                    vehicle_classes=analysis_result.get("vehicle_classes"),
                    vehicle_density=analysis_result.get("vehicle_density", 0.0),
                    traffic_flow=analysis_result.get("traffic_flow", 0.0),
                    congestion_level=analysis_result.get("congestion_level", "low"),
                    metadata_={"processed_frames": summary.get("processed_frames", 0)},
                )
                db.add(record)
                db.commit()
                logger.info(
                    f"ITME: Saved TrafficRecord for location_id={cctv.location_id}, "
                    f"vehicles={record.vehicle_count}, congestion={record.congestion_level}"
                )

        else:
            # IPSME: Crowd Feature Extraction + Analysis + Risk Estimation
            extractor = CrowdFeatureExtractor()
            analyser = CrowdAnalyser()
            risk_estimator = RiskEstimator()

            def frame_callback(frame_idx, detections):
                features = extractor.extract_features(detections)
                frame_features.append(features)

            summary = pipeline.process_video(video_path, frame_callback)

            if frame_features:
                agg_features = extractor.aggregate_features(frame_features)
                analysis_result = analyser.analyse(agg_features)
                risk_level = risk_estimator.estimate_risk(analysis_result)

                record = CrowdRecord(
                    cctv_source_id=cctv.id,
                    location_id=cctv.location_id,
                    recorded_at=datetime.now(timezone.utc),
                    person_count=analysis_result.get("person_count", 0),
                    crowd_density=analysis_result.get("crowd_density", 0.0),
                    crowd_flow=analysis_result.get("crowd_flow", 0.0),
                    growth_rate=analysis_result.get("growth_rate", 0.0),
                    movement_patterns=analysis_result.get("movement_patterns"),
                    crowd_level=analysis_result.get("crowd_level", "normal"),
                    metadata_={"processed_frames": summary.get("processed_frames", 0), "risk_level": risk_level},
                )
                db.add(record)
                db.commit()
                logger.info(
                    f"IPSME: Saved CrowdRecord for location_id={cctv.location_id}, "
                    f"persons={record.person_count}, level={record.crowd_level}, risk={risk_level}"
                )

    except Exception as e:
        logger.error(f"Error processing video for CCTV {cctv_id}: {e}", exc_info=True)
        db.rollback()
    finally:
        db.close()


@router.post("/{cctv_id}", status_code=status.HTTP_202_ACCEPTED)
def trigger_video_processing(
    cctv_id: int,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    _user: User = Depends(get_government_user),
):
    """
    Trigger the AI pipeline to process a CCTV video source in the background.

    - Traffic CCTV sources are processed by the ITME engine.
    - Crowd CCTV sources are processed by the IPSME engine.
    - Both share the common CV pipeline (OpenCV → YOLOv11 → ByteTrack).
    """
    cctv = db.query(CCTVSource).filter(CCTVSource.id == cctv_id).first()
    if not cctv:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="CCTV source not found.")

    if not cctv.is_active:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="CCTV source is not active.")

    background_tasks.add_task(_process_video_task, cctv_id)

    return {
        "message": f"Video processing triggered for '{cctv.name}'.",
        "cctv_id": cctv_id,
        "domain": cctv.domain,
        "engine": "ITME" if cctv.domain == "traffic" else "IPSME",
    }


@router.post("/batch", status_code=status.HTTP_202_ACCEPTED)
def trigger_batch_processing(
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    _user: User = Depends(get_government_user),
):
    """
    Trigger the AI pipeline for ALL active CCTV sources.
    Useful for batch/demo processing of all recorded videos.
    """
    active_sources = db.query(CCTVSource).filter(CCTVSource.is_active == True).all()
    if not active_sources:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No active CCTV sources found.")

    triggered = []
    for cctv in active_sources:
        background_tasks.add_task(_process_video_task, cctv.id)
        triggered.append({"id": cctv.id, "name": cctv.name, "domain": cctv.domain})

    return {
        "message": f"Batch processing triggered for {len(triggered)} CCTV source(s).",
        "sources": triggered,
    }
