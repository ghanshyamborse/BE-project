"""
Crowd Analyser.
===============
Analyses extracted crowd features to determine crowd conditions.
"""

from typing import Any


class CrowdAnalyser:
    """Analyses crowd features to determine current conditions."""

    def __init__(
        self,
        density_threshold_moderate: float = 1.0, # persons per sq m
        density_threshold_high: float = 2.5,
    ):
        self.threshold_moderate = density_threshold_moderate
        self.threshold_high = density_threshold_high

    def analyse(self, features: dict[str, Any]) -> dict[str, Any]:
        """
        Determine crowd level based on extracted features.
        
        Args:
            features: Dictionary from CrowdFeatureExtractor.
            
        Returns:
            Dictionary with the calculated crowd level.
        """
        density = features.get("crowd_density", 0.0)

        if density >= self.threshold_high:
            crowd_level = "high"
        elif density >= self.threshold_moderate:
            crowd_level = "moderate"
        else:
            crowd_level = "normal"

        return {
            **features,
            "crowd_level": crowd_level
        }
