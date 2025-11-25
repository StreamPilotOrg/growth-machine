"""
Validation utilities for experiments and data quality.
"""
from typing import List, Tuple
from src.models.experiment import Experiment, ICEScore
from src.models.hypothesis import HypothesisComponents


class ExperimentValidator:
    """Validate experiment data quality."""

    @staticmethod
    def validate_experiment(experiment: Experiment) -> Tuple[bool, List[str]]:
        """
        Validate experiment has all required fields and quality data.

        Args:
            experiment: Experiment to validate

        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        errors = []

        # Required fields
        if not experiment.title or len(experiment.title.strip()) < 5:
            errors.append("Title must be at least 5 characters")

        if not experiment.hypothesis or len(experiment.hypothesis.strip()) < 20:
            errors.append("Hypothesis must be at least 20 characters")

        if not experiment.target_audience:
            errors.append("Target audience is required")

        if not experiment.proposed_change:
            errors.append("Proposed change is required")

        if not experiment.expected_outcome:
            errors.append("Expected outcome is required")

        if not experiment.rationale or len(experiment.rationale.strip()) < 15:
            errors.append("Rationale must be at least 15 characters")

        # ICE Score validation
        if experiment.ice_score:
            if not experiment.ice_score.validate():
                errors.append("ICE scores must be between 1 and 10")

        # Category-specific validations
        if experiment.category.value not in ["acquisition", "activation", "retention", "revenue", "referral"]:
            errors.append(f"Invalid category: {experiment.category.value}")

        return len(errors) == 0, errors

    @staticmethod
    def validate_for_execution(experiment: Experiment) -> Tuple[bool, List[str]]:
        """
        Validate experiment is ready to move to active status.

        Args:
            experiment: Experiment to validate

        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        is_valid, errors = ExperimentValidator.validate_experiment(experiment)

        # Additional requirements for execution
        if not experiment.ice_score:
            errors.append("Experiment must be scored before execution")

        if not experiment.success_criteria:
            errors.append("Success criteria must be defined")

        if not experiment.testing_method:
            errors.append("Testing method must be specified")

        return len(errors) == 0, errors

    @staticmethod
    def validate_results(experiment: Experiment) -> Tuple[bool, List[str]]:
        """
        Validate experiment has complete results data.

        Args:
            experiment: Experiment to validate

        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        errors = []

        if not experiment.results:
            errors.append("No results data provided")
            return False, errors

        if not experiment.results.primary_metric:
            errors.append("Primary metric is required")

        if experiment.results.primary_metric_value is None:
            errors.append("Primary metric value is required")

        if experiment.results.baseline_value is None:
            errors.append("Baseline value is required for comparison")

        # Calculate change if not provided
        if experiment.results.change_percentage is None:
            if experiment.results.baseline_value and experiment.results.baseline_value > 0:
                experiment.results.change_percentage = (
                    (experiment.results.primary_metric_value - experiment.results.baseline_value)
                    / experiment.results.baseline_value * 100
                )

        return len(errors) == 0, errors


class DataQualityChecker:
    """Check data quality and completeness."""

    @staticmethod
    def check_hypothesis_quality(hypothesis: str) -> Tuple[int, List[str]]:
        """
        Check hypothesis quality and provide score.

        Args:
            hypothesis: Hypothesis statement

        Returns:
            Tuple of (quality_score 0-100, list_of_suggestions)
        """
        score = 100
        suggestions = []

        # Check length
        if len(hypothesis) < 50:
            score -= 20
            suggestions.append("Hypothesis is too brief - add more detail")
        elif len(hypothesis) > 500:
            score -= 10
            suggestions.append("Hypothesis is very long - consider being more concise")

        # Check for key components
        keywords = {
            "believe": 10,
            "for": 5,
            "will result in": 15,
            "because": 15,
            "confidence": 10,
            "when we see": 10
        }

        for keyword, points in keywords.items():
            if keyword.lower() not in hypothesis.lower():
                score -= points
                suggestions.append(f"Consider adding '{keyword}' to follow hypothesis template")

        # Check for specificity
        vague_words = ["improve", "increase", "better", "more"]
        if any(word in hypothesis.lower() for word in vague_words):
            if not any(char.isdigit() for char in hypothesis):
                score -= 10
                suggestions.append("Add specific metrics or percentages for clarity")

        return max(0, score), suggestions

    @staticmethod
    def check_ice_score_consistency(experiment: Experiment) -> Tuple[bool, List[str]]:
        """
        Check if ICE scores are consistent with experiment description.

        Args:
            experiment: Experiment to check

        Returns:
            Tuple of (is_consistent, list_of_warnings)
        """
        warnings = []

        if not experiment.ice_score:
            return True, ["No ICE score to validate"]

        # High impact but low confidence
        if experiment.ice_score.impact >= 8 and experiment.ice_score.confidence <= 4:
            warnings.append(
                "High impact with low confidence - ensure you have supporting evidence"
            )

        # High ease but complex description
        if experiment.ice_score.ease >= 8:
            complex_keywords = ["redesign", "rebuild", "refactor", "overhaul"]
            if any(keyword in experiment.proposed_change.lower() for keyword in complex_keywords):
                warnings.append(
                    "Ease score seems high for a complex change - verify implementation complexity"
                )

        # Low ease but simple description
        if experiment.ice_score.ease <= 3:
            simple_keywords = ["copy", "text", "button", "color", "image"]
            if any(keyword in experiment.proposed_change.lower() for keyword in simple_keywords):
                warnings.append(
                    "Ease score seems low for a simple change - verify if it's really complex"
                )

        # High confidence without rationale
        if experiment.ice_score.confidence >= 8 and len(experiment.rationale) < 30:
            warnings.append(
                "High confidence score but limited rationale - add supporting evidence"
            )

        return len(warnings) == 0, warnings

    @staticmethod
    def check_completeness(experiment: Experiment) -> dict:
        """
        Check overall experiment completeness and return percentages.

        Args:
            experiment: Experiment to check

        Returns:
            Dictionary with completeness percentages and missing fields
        """
        required_fields = {
            "title": experiment.title,
            "hypothesis": experiment.hypothesis,
            "target_audience": experiment.target_audience,
            "proposed_change": experiment.proposed_change,
            "expected_outcome": experiment.expected_outcome,
            "rationale": experiment.rationale,
        }

        optional_fields = {
            "ice_score": experiment.ice_score,
            "success_criteria": experiment.success_criteria,
            "testing_method": experiment.testing_method,
            "tags": len(experiment.tags) > 0,
            "owner": experiment.owner,
        }

        results_fields = {
            "results": experiment.results,
            "learnings": experiment.learnings
        }

        # Calculate completeness
        required_complete = sum(1 for v in required_fields.values() if v)
        optional_complete = sum(1 for v in optional_fields.values() if v)
        results_complete = sum(1 for v in results_fields.values() if v)

        required_pct = (required_complete / len(required_fields)) * 100
        optional_pct = (optional_complete / len(optional_fields)) * 100
        results_pct = (results_complete / len(results_fields)) * 100

        missing = []
        for field, value in {**required_fields, **optional_fields, **results_fields}.items():
            if not value:
                missing.append(field)

        return {
            "required_completeness": required_pct,
            "optional_completeness": optional_pct,
            "results_completeness": results_pct,
            "overall_completeness": (required_pct + optional_pct + results_pct) / 3,
            "missing_fields": missing
        }
