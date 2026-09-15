"""
Image Preprocessor.
===================
Handles basic image preprocessing before sending to YOLO.
"""

import cv2
import numpy as np


class ImagePreprocessor:
    """Preprocesses frames for object detection."""

    def __init__(self, target_size: tuple[int, int] | None = None):
        """
        Args:
            target_size: Optional (width, height) to resize frames.
                         If None, keeps original size (YOLO handles resizing internally).
        """
        self.target_size = target_size

    def preprocess(self, frame: np.ndarray) -> np.ndarray:
        """
        Preprocess a single frame.
        Applies resizing and basic enhancement if necessary.
        """
        processed_frame = frame.copy()

        # Resize if specified
        if self.target_size is not None:
            processed_frame = cv2.resize(processed_frame, self.target_size)

        # Basic enhancement (optional, depending on CCTV quality)
        # E.g., CLAHE for contrast improvement
        # lab = cv2.cvtColor(processed_frame, cv2.COLOR_BGR2LAB)
        # l, a, b = cv2.split(lab)
        # clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
        # cl = clahe.apply(l)
        # limg = cv2.merge((cl, a, b))
        # processed_frame = cv2.cvtColor(limg, cv2.COLOR_LAB2BGR)

        return processed_frame
