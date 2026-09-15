"""
Traffic Analyser.
=================
Analyses extracted traffic features to determine congestion levels.
(This is the rule-based / CV-calculated analysis, not the ML prediction).
"""

from typing import Any


class TrafficAnalyser:
    """Analyses traffic features to determine current conditions."""

    def __init__(
        self,
        density_threshold_moderate: float = 15.0, # vehicles per 1000 sq m
        density_threshold_high: float = 30.0,
    ):
        self.threshold_moderate = density_threshold_moderate
        self.threshold_high = density_threshold_high

    def analyse(self, features: dict[str, Any]) -> dict[str, Any]:
        """
        Determine congestion level based on extracted features.
        
        Args:
            features: Dictionary from TrafficFeatureExtractor.
            
        Returns:
            Dictionary with the calculated congestion level.
        """
        density = features.get("vehicle_density", 0.0)

        if density >= self.threshold_high:
            congestion_level = "high"
        elif density >= self.threshold_moderate:
            congestion_level = "moderate"
        else:
            congestion_level = "low"

        return {
            **features,
            "congestion_level": congestion_level
        }
