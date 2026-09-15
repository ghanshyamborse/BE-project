"""
Shared AI Pipeline orchestration.
=================================
Orchestrates the OpenCV -> Preprocessing -> Detection/Tracking pipeline.
"""

import logging
from typing import Any, Callable

from ai_engine.shared.detector import DetectorTracker
from ai_engine.shared.image_preprocessor import ImagePreprocessor
from ai_engine.shared.video_processor import VideoProcessor

logger = logging.getLogger(__name__)


class AIPipeline:
    """
    Shared pipeline for video processing, detection, and tracking.
    Domain-specific engines (ITME/IPSME) inherit or compose this.
    """

    def __init__(
        self,
        model_path: str = "yolo11n.pt",
        confidence_threshold: float = 0.5,
        target_fps: int = 5,
        classes: list[int] | None = None,
        target_size: tuple[int, int] | None = None,
    ):
        """
        Initialize the shared pipeline components.
        """
        self.target_fps = target_fps
        self.preprocessor = ImagePreprocessor(target_size=target_size)
        
        # Detector handles both detection and tracking via Ultralytics
        self.detector = DetectorTracker(
            model_path=model_path,
            confidence_threshold=confidence_threshold,
            classes=classes,
        )

    def process_video(
        self, 
        video_path: str, 
        frame_callback: Callable[[int, list[dict[str, Any]]], None] | None = None
    ) -> dict[str, Any]:
        """
        Process an entire video through the pipeline.
        
        Args:
            video_path: Path to the video file.
            frame_callback: Optional callback function called per frame with detection results.
                            Used by domain engines to aggregate features over time.
                            
        Returns:
            Dictionary with processing summary.
        """
        logger.info(f"Starting pipeline for {video_path}")
        
        total_extracted_frames = 0
        total_detections = 0
        
        with VideoProcessor(video_path, target_fps=self.target_fps) as vp:
            for frame_idx, frame in vp.extract_frames():
                
                # 1. Preprocess
                processed_frame = self.preprocessor.preprocess(frame)
                
                # 2. Detect & Track
                detected_objects = self.detector.process_frame(processed_frame)
                
                total_extracted_frames += 1
                total_detections += len(detected_objects)
                
                # 3. Domain-specific aggregation via callback
                if frame_callback:
                    frame_callback(frame_idx, detected_objects)
                    
        logger.info(f"Pipeline complete. Processed {total_extracted_frames} frames, found {total_detections} objects overall.")
        
        return {
            "processed_frames": total_extracted_frames,
            "total_detections": total_detections,
        }
