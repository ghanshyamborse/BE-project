"""
Risk Estimator.
===============
Estimates potential stampede/safety risk based on crowd conditions.
"""

from typing import Any


class RiskEstimator:
    """Estimates potential risk based on crowd analysis."""

    def estimate_risk(self, crowd_analysis: dict[str, Any]) -> str:
        """
        Estimate the potential risk level.
        
        Args:
            crowd_analysis: Output from CrowdAnalyser containing crowd_level and features.
            
        Returns:
            Risk level string ('low', 'moderate', 'high').
        """
        level = crowd_analysis.get("crowd_level", "normal")
        growth_rate = crowd_analysis.get("growth_rate", 0.0)
        
        # Simple rule-based risk estimation.
        # In a real system, this would be more complex and incorporate movement patterns.
        
        if level == "high":
            if growth_rate > 5.0: # Rapidly increasing high crowd
                return "high"
            return "moderate"
        elif level == "moderate":
            if growth_rate > 10.0:
                 return "moderate"
            return "low"
        else:
            return "low"
