"""
Traffic Feature Extractor.
==========================
Extracts traffic-specific features from YOLO/ByteTrack detections.
"""

from typing import Any


class TrafficFeatureExtractor:
    """Extracts traffic features from object detections."""

    def __init__(self, road_area_sq_meters: float = 1000.0):
        """
        Args:
            road_area_sq_meters: Estimated area of the monitored road segment.
                                 Used for calculating density.
        """
        self.road_area_sq_meters = road_area_sq_meters
        
        # Define vehicle classes based on COCO dataset (used by YOLO default)
        # 2: car, 3: motorcycle, 5: bus, 7: truck
        self.vehicle_classes = {2, 3, 5, 7}

    def extract_features(self, detected_objects: list[dict[str, Any]]) -> dict[str, Any]:
        """
        Extract traffic features from a single frame's detections.
        
        Args:
            detected_objects: List of detection dictionaries from DetectorTracker.
            
        Returns:
            Dictionary of extracted features (count, classes, density).
        """
        vehicle_count = 0
        class_counts = {"car": 0, "motorcycle": 0, "bus": 0, "truck": 0}

        for obj in detected_objects:
            cls_id = obj["class_id"]
            if cls_id in self.vehicle_classes:
                vehicle_count += 1
                cls_name = obj.get("class_name", "unknown")
                if cls_name in class_counts:
                    class_counts[cls_name] += 1
                else:
                    class_counts[cls_name] = 1

        # Calculate density (vehicles per 1000 sq meters)
        density = (vehicle_count / self.road_area_sq_meters) * 1000 if self.road_area_sq_meters > 0 else 0.0

        return {
            "vehicle_count": vehicle_count,
            "vehicle_classes": class_counts,
            "vehicle_density": round(density, 4),
            # Flow would typically require multi-frame aggregation (tracking line crossing).
            # For simplicity in this snapshot, we leave it at 0.0 or calculate a proxy.
            "traffic_flow": 0.0, 
        }

    def aggregate_features(self, frame_features_list: list[dict[str, Any]]) -> dict[str, Any]:
        """
        Aggregate features over a video segment (multiple frames).
        Returns the average/max metrics for the segment.
        """
        if not frame_features_list:
            return {
                "vehicle_count": 0,
                "vehicle_classes": {},
                "vehicle_density": 0.0,
                "traffic_flow": 0.0
            }

        total_frames = len(frame_features_list)
        avg_count = sum(f["vehicle_count"] for f in frame_features_list) / total_frames
        max_count = max(f["vehicle_count"] for f in frame_features_list)
        avg_density = sum(f["vehicle_density"] for f in frame_features_list) / total_frames

        # Aggregate class counts (take the max seen in any single frame as a proxy for total distinct vehicles if flow isn't tracked properly, or average)
        agg_classes = {"car": 0, "motorcycle": 0, "bus": 0, "truck": 0}
        for cls in agg_classes:
            agg_classes[cls] = int(sum(f["vehicle_classes"].get(cls, 0) for f in frame_features_list) / total_frames)

        return {
            "vehicle_count": int(avg_count),  # Using average for the segment
            "max_vehicle_count": max_count,
            "vehicle_classes": agg_classes,
            "vehicle_density": round(avg_density, 4),
            "traffic_flow": 0.0, # Placeholder
        }
