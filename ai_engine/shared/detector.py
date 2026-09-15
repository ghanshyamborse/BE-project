"""
Detector and Tracker using YOLOv11 and ByteTrack via Ultralytics.
================================================================
Wraps the ultralytics library to provide detection and tracking.
"""

import logging
from typing import Any

import numpy as np
from ultralytics import YOLO

logger = logging.getLogger(__name__)


class DetectorTracker:
    """
    Wrapper for YOLOv11 + ByteTrack.
    Uses ultralytics native tracking API (`model.track()`).
    """

    def __init__(
        self,
        model_path: str = "yolo11n.pt",
        confidence_threshold: float = 0.5,
        tracker_config: str = "bytetrack.yaml",
        classes: list[int] | None = None,
    ):
        """
        Args:
            model_path: Path to the YOLO weights (e.g., yolo11n.pt).
            confidence_threshold: Minimum confidence for detection.
            tracker_config: Path to tracker config or name (e.g., 'bytetrack.yaml').
            classes: Optional list of class IDs to detect (e.g., [0] for person, [2,3,5,7] for vehicles).
        """
        logger.info(f"Loading YOLO model from {model_path}...")
        self.model = YOLO(model_path)
        self.confidence_threshold = confidence_threshold
        self.tracker_config = tracker_config
        self.classes = classes

    def process_frame(self, frame: np.ndarray) -> list[dict[str, Any]]:
        """
        Run detection and tracking on a single frame.

        Returns:
            List of dictionaries containing tracking info:
            [{'track_id': 1, 'class_id': 0, 'class_name': 'person', 'bbox': [x1, y1, x2, y2], 'conf': 0.85}, ...]
        """
        # Run tracking. persist=True is crucial for keeping tracks across frames
        results = self.model.track(
            source=frame,
            persist=True,
            tracker=self.tracker_config,
            conf=self.confidence_threshold,
            classes=self.classes,
            verbose=False,
        )

        detected_objects = []

        if len(results) > 0:
            result = results[0]
            
            # Check if there are boxes and track IDs
            if result.boxes is not None and result.boxes.id is not None:
                boxes = result.boxes.xyxy.cpu().numpy()
                track_ids = result.boxes.id.int().cpu().numpy()
                class_ids = result.boxes.cls.int().cpu().numpy()
                confidences = result.boxes.conf.cpu().numpy()

                for bbox, track_id, cls_id, conf in zip(boxes, track_ids, class_ids, confidences):
                    detected_objects.append({
                        "track_id": int(track_id),
                        "class_id": int(cls_id),
                        "class_name": self.model.names[int(cls_id)],
                        "bbox": bbox.tolist(),
                        "conf": float(conf),
                    })
                    
        return detected_objects
