"""
ICE Framework scorer for prioritizing growth experiments.

ICE = Impact × Confidence × Ease

Impact: How much will this move the key metric? (1-10)
Confidence: How certain are we this will work? (1-10)
Ease: How easy is this to implement? (1-10)
"""
from typing import Optional, Dict, List
from src.models.experiment import Experiment, ICEScore


class ICEScorer:
    """
    ICE Framework scorer for prioritizing experiments.
    """

    # Scoring guidelines for consistency
    IMPACT_GUIDELINES = {
        "1-3": "Low impact - Minor improvement to non-critical metrics",
        "4-7": "Medium impact - Noticeable improvement to important metrics",
        "8-10": "High impact - Significant improvement to key North Star metrics"
    }

    CONFIDENCE_GUIDELINES = {
        "1-3": "Low confidence - Speculative, no supporting data",
        "4-7": "Medium confidence - Some evidence from research or analogous experiments",
        "8-10": "High confidence - Strong evidence from data, user research, or similar tests"
    }

    EASE_GUIDELINES = {
        "1-3": "Low ease - Complex, requires significant resources (>2 days)",
        "4-7": "Medium ease - Moderate complexity (1-2 days)",
        "8-10": "High ease - Simple to implement (<1 day)"
    }

    @staticmethod
    def calculate_score(impact: int, confidence: int, ease: int) -> ICEScore:
        """
        Calculate ICE score from individual components.

        Args:
            impact: Impact score (1-10)
            confidence: Confidence score (1-10)
            ease: Ease score (1-10)

        Returns:
            ICEScore object

        Raises:
            ValueError: If any score is not in 1-10 range
        """
        ice_score = ICEScore(impact=impact, confidence=confidence, ease=ease)

        if not ice_score.validate():
            raise ValueError("All scores must be between 1 and 10")

        return ice_score

    @staticmethod
    def score_experiment(
        experiment: Experiment,
        impact: int,
        confidence: int,
        ease: int
    ) -> Experiment:
        """
        Score an experiment using ICE framework.

        Args:
            experiment: Experiment to score
            impact: Impact score (1-10)
            confidence: Confidence score (1-10)
            ease: Ease score (1-10)

        Returns:
            Updated experiment with ICE score

        Raises:
            ValueError: If any score is not in 1-10 range
        """
        experiment.ice_score = ICEScorer.calculate_score(impact, confidence, ease)
        return experiment

    @staticmethod
    def prioritize_experiments(experiments: List[Experiment]) -> List[Experiment]:
        """
        Prioritize a list of experiments by ICE score (highest first).

        Args:
            experiments: List of experiments to prioritize

        Returns:
            Sorted list of experiments (highest ICE score first)
        """
        # Filter experiments that have ICE scores
        scored = [exp for exp in experiments if exp.ice_score is not None]
        unscored = [exp for exp in experiments if exp.ice_score is None]

        # Sort by total ICE score (descending)
        scored.sort(key=lambda exp: exp.ice_score.total, reverse=True)

        # Return scored experiments first, then unscored
        return scored + unscored

    @staticmethod
    def get_scoring_guidelines() -> Dict[str, Dict[str, str]]:
        """Get ICE scoring guidelines."""
        return {
            "impact": ICEScorer.IMPACT_GUIDELINES,
            "confidence": ICEScorer.CONFIDENCE_GUIDELINES,
            "ease": ICEScorer.EASE_GUIDELINES
        }

    @staticmethod
    def suggest_impact_score(
        metric_change_expected: Optional[float] = None,
        is_north_star_metric: bool = False,
        rationale: str = ""
    ) -> int:
        """
        Suggest an impact score based on experiment characteristics.

        Args:
            metric_change_expected: Expected percentage change in metric
            is_north_star_metric: Whether this affects the North Star metric
            rationale: Reasoning for the experiment

        Returns:
            Suggested impact score (1-10)
        """
        score = 5  # Start with medium

        # Adjust based on metric importance
        if is_north_star_metric:
            score += 2

        # Adjust based on expected change
        if metric_change_expected is not None:
            if metric_change_expected >= 20:
                score += 3
            elif metric_change_expected >= 10:
                score += 2
            elif metric_change_expected >= 5:
                score += 1
            elif metric_change_expected < 2:
                score -= 1

        # Ensure score is within bounds
        return max(1, min(10, score))

    @staticmethod
    def suggest_confidence_score(
        has_data_support: bool = False,
        has_user_research: bool = False,
        has_similar_experiment: bool = False,
        rationale_length: int = 0
    ) -> int:
        """
        Suggest a confidence score based on supporting evidence.

        Args:
            has_data_support: Whether there's quantitative data supporting the hypothesis
            has_user_research: Whether there's qualitative user research
            has_similar_experiment: Whether similar experiments have been run
            rationale_length: Length of rationale (indicator of thought depth)

        Returns:
            Suggested confidence score (1-10)
        """
        score = 3  # Start with low-medium

        if has_data_support:
            score += 3
        if has_user_research:
            score += 2
        if has_similar_experiment:
            score += 2

        # Bonus for detailed rationale
        if rationale_length > 100:
            score += 1

        # Ensure score is within bounds
        return max(1, min(10, score))

    @staticmethod
    def suggest_ease_score(
        estimated_hours: Optional[float] = None,
        requires_engineering: bool = True,
        requires_design: bool = False,
        requires_external_resources: bool = False
    ) -> int:
        """
        Suggest an ease score based on implementation complexity.

        Args:
            estimated_hours: Estimated hours to implement
            requires_engineering: Whether engineering work is needed
            requires_design: Whether design work is needed
            requires_external_resources: Whether external resources are needed

        Returns:
            Suggested ease score (1-10)
        """
        if estimated_hours is not None:
            # Growth experiments should be <2 days (16 hours)
            if estimated_hours <= 4:
                score = 9
            elif estimated_hours <= 8:
                score = 7
            elif estimated_hours <= 16:
                score = 5
            else:
                score = 3
        else:
            score = 5

        # Adjust for resource requirements
        if requires_design:
            score -= 1
        if requires_external_resources:
            score -= 2

        # Ensure score is within bounds
        return max(1, min(10, score))

    @staticmethod
    def interpret_score(total_score: int) -> Dict[str, str]:
        """
        Interpret the total ICE score and provide recommendations.

        Args:
            total_score: Total ICE score (Impact × Confidence × Ease)

        Returns:
            Dictionary with interpretation and recommendation
        """
        if total_score >= 700:
            priority = "Critical Priority"
            recommendation = "Implement immediately - high impact, high confidence, easy to execute"
            color = "green"
        elif total_score >= 500:
            priority = "High Priority"
            recommendation = "Strong candidate - move to pipeline quickly"
            color = "green"
        elif total_score >= 300:
            priority = "Medium Priority"
            recommendation = "Good experiment - add to pipeline when resources available"
            color = "yellow"
        elif total_score >= 150:
            priority = "Low Priority"
            recommendation = "Consider if higher priority items are exhausted"
            color = "yellow"
        else:
            priority = "Very Low Priority"
            recommendation = "Deprioritize - low expected value or high cost"
            color = "red"

        return {
            "priority": priority,
            "recommendation": recommendation,
            "color": color
        }
