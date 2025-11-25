"""
Hypothesis model and utilities for structured hypothesis generation.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class HypothesisComponents:
    """
    Structured components of a hypothesis following the standard template:

    "We believe that [change/lever/solution]
    for [audience/segment]
    will result in [goal/outcome]
    because [rationale/evidence].

    We will have confidence to proceed when we see [metrics/evidence]."
    """
    proposed_change: str
    target_audience: str
    expected_outcome: str
    rationale: str
    success_criteria: str
    testing_method: Optional[str] = None
    timeframe: Optional[str] = None

    def to_full_hypothesis(self) -> str:
        """Generate full hypothesis statement from components."""
        hypothesis = (
            f"We believe that {self.proposed_change} "
            f"for {self.target_audience} "
            f"will result in {self.expected_outcome} "
            f"because {self.rationale}.\n\n"
            f"We will have confidence to proceed when we see {self.success_criteria}"
        )

        if self.testing_method:
            hypothesis += f" by {self.testing_method}"

        if self.timeframe:
            hypothesis += f" over {self.timeframe}"

        hypothesis += "."

        return hypothesis

    def validate(self) -> tuple[bool, list[str]]:
        """
        Validate that all required components are present and meaningful.
        Returns (is_valid, list_of_errors)
        """
        errors = []

        if not self.proposed_change or len(self.proposed_change.strip()) < 10:
            errors.append("Proposed change must be at least 10 characters")

        if not self.target_audience or len(self.target_audience.strip()) < 3:
            errors.append("Target audience must be specified")

        if not self.expected_outcome or len(self.expected_outcome.strip()) < 10:
            errors.append("Expected outcome must be at least 10 characters")

        if not self.rationale or len(self.rationale.strip()) < 15:
            errors.append("Rationale must be at least 15 characters and provide evidence/reasoning")

        if not self.success_criteria or len(self.success_criteria.strip()) < 10:
            errors.append("Success criteria must be specific and measurable")

        return len(errors) == 0, errors


class HypothesisTemplates:
    """Common hypothesis templates for different growth scenarios."""

    @staticmethod
    def onboarding_optimization() -> str:
        """Template for onboarding flow experiments."""
        return """We believe that [improving/changing specific onboarding step]
for [user segment]
will result in [X% increase in activation/completion rate]
because [user research insight or data showing drop-off].

We will have confidence when we see [specific metric] by [testing method] for [timeframe]."""

    @staticmethod
    def pricing_experiment() -> str:
        """Template for pricing experiments."""
        return """We believe that [pricing change or presentation]
for [customer segment]
will result in [improved conversion/revenue metric]
because [competitive analysis or customer feedback].

We will have confidence when we see [conversion rate or revenue change] by [A/B test] for [timeframe]."""

    @staticmethod
    def feature_adoption() -> str:
        """Template for feature adoption experiments."""
        return """We believe that [feature promotion or UX change]
for [target user segment]
will result in [X% increase in feature adoption/engagement]
because [usage data or user interviews showing need].

We will have confidence when we see [engagement metrics] by [testing method] for [timeframe]."""

    @staticmethod
    def retention_improvement() -> str:
        """Template for retention experiments."""
        return """We believe that [retention mechanism: email, notification, feature]
for [at-risk user segment]
will result in [X% reduction in churn or increase in retention]
because [churn analysis or user feedback].

We will have confidence when we see [retention metrics] by [cohort analysis] for [timeframe]."""

    @staticmethod
    def acquisition_channel() -> str:
        """Template for acquisition experiments."""
        return """We believe that [new channel or messaging]
for [target audience]
will result in [CAC reduction or volume increase]
because [market research or channel performance data].

We will have confidence when we see [acquisition metrics and CAC] by [channel testing] for [timeframe]."""

    @staticmethod
    def get_all_templates() -> dict[str, str]:
        """Get all available templates."""
        return {
            "onboarding_optimization": HypothesisTemplates.onboarding_optimization(),
            "pricing_experiment": HypothesisTemplates.pricing_experiment(),
            "feature_adoption": HypothesisTemplates.feature_adoption(),
            "retention_improvement": HypothesisTemplates.retention_improvement(),
            "acquisition_channel": HypothesisTemplates.acquisition_channel()
        }
