"""
Crowd Feature Extractor.
========================
Extracts crowd-specific features from YOLO/ByteTrack detections.
"""

from typing import Any


class CrowdFeatureExtractor:
    """Extracts crowd features from object detections."""

    def __init__(self, public_area_sq_meters: float = 500.0):
        """
        Args:
            public_area_sq_meters: Estimated area of the monitored public space.
                                   Used for calculating density.
        """
        self.public_area_sq_meters = public_area_sq_meters
        
        # Define person class based on COCO dataset (used by YOLO default)
        # 0: person
        self.person_class = 0

    def extract_features(self, detected_objects: list[dict[str, Any]]) -> dict[str, Any]:
        """
        Extract crowd features from a single frame's detections.
        
        Args:
            detected_objects: List of detection dictionaries from DetectorTracker.
            
        Returns:
            Dictionary of extracted features (count, density).
        """
        person_count = 0

        for obj in detected_objects:
            if obj["class_id"] == self.person_class:
                person_count += 1

        # Calculate density (persons per sq meter)
        density = person_count / self.public_area_sq_meters if self.public_area_sq_meters > 0 else 0.0

        return {
            "person_count": person_count,
            "crowd_density": round(density, 4),
            # Flow, growth rate, movement patterns would require tracking over time.
            "crowd_flow": 0.0,
            "growth_rate": 0.0,
            "movement_patterns": {}
        }

    def aggregate_features(self, frame_features_list: list[dict[str, Any]]) -> dict[str, Any]:
        """
        Aggregate features over a video segment (multiple frames).
        Returns the average/max metrics for the segment.
        """
        if not frame_features_list:
            return {
                "person_count": 0,
                "crowd_density": 0.0,
                "crowd_flow": 0.0,
                "growth_rate": 0.0,
                "movement_patterns": {}
            }

        total_frames = len(frame_features_list)
        avg_count = sum(f["person_count"] for f in frame_features_list) / total_frames
        max_count = max(f["person_count"] for f in frame_features_list)
        avg_density = sum(f["crowd_density"] for f in frame_features_list) / total_frames

        # Calculate a simple growth rate proxy if there's enough frames
        growth_rate = 0.0
        if total_frames > 1:
            first_count = frame_features_list[0]["person_count"]
            last_count = frame_features_list[-1]["person_count"]
            # difference in count over the segment
            growth_rate = last_count - first_count

        return {
            "person_count": int(avg_count), 
            "max_person_count": max_count,
            "crowd_density": round(avg_density, 4),
            "crowd_flow": 0.0,
            "growth_rate": round(growth_rate, 2),
            "movement_patterns": {"dominant_direction": "unknown"} # Placeholder
        }
