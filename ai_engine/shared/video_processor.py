"""
Video Processor.
================
Handles reading recorded videos and extracting frames using OpenCV.
"""

import logging
from pathlib import Path

import cv2

logger = logging.getLogger(__name__)


class VideoProcessor:
    """Reads video files and yields frames at a specified rate."""

    def __init__(self, video_path: str, target_fps: int = 5):
        """
        Args:
            video_path: Path to the recorded video file.
            target_fps: Frames to extract per second (to reduce processing load).
        """
        self.video_path = Path(video_path)
        if not self.video_path.exists():
            raise FileNotFoundError(f"Video file not found: {self.video_path}")

        self.target_fps = target_fps
        self.cap = cv2.VideoCapture(str(self.video_path))
        
        if not self.cap.isOpened():
            raise ValueError(f"Could not open video file: {self.video_path}")

        self.original_fps = self.cap.get(cv2.CAP_PROP_FPS)
        self.total_frames = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
        self.width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        # Calculate how many frames to skip to achieve target_fps
        if self.target_fps >= self.original_fps or self.target_fps <= 0:
            self.frame_skip = 1
        else:
            self.frame_skip = int(self.original_fps / self.target_fps)

        logger.info(
            f"Opened video {self.video_path.name}: {self.width}x{self.height} @ {self.original_fps}fps. "
            f"Extracting at {self.target_fps}fps (skip every {self.frame_skip} frames)."
        )

    def extract_frames(self):
        """Yields (frame_number, frame) at the target frame rate."""
        frame_idx = 0
        extracted_idx = 0

        while self.cap.isOpened():
            ret, frame = self.cap.read()
            if not ret:
                break

            # Only yield frames according to the skip rate
            if frame_idx % self.frame_skip == 0:
                yield extracted_idx, frame
                extracted_idx += 1

            frame_idx += 1

    def release(self):
        """Release the video capture object."""
        self.cap.release()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.release()
