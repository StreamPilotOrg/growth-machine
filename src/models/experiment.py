"""
Experiment data model for growth experiments.
"""
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional, Dict, List
import uuid


class ExperimentStatus(Enum):
    """Experiment lifecycle stages."""
    BACKLOG = "backlog"
    PIPELINE = "pipeline"
    ACTIVE = "active"
    COMPLETED = "completed"
    ARCHIVED = "archived"


class ExperimentCategory(Enum):
    """Funnel stage categories."""
    ACQUISITION = "acquisition"
    ACTIVATION = "activation"
    RETENTION = "retention"
    REVENUE = "revenue"
    REFERRAL = "referral"


@dataclass
class ICEScore:
    """ICE Framework scoring."""
    impact: int  # 1-10: How much will this move the key metric?
    confidence: int  # 1-10: How certain are we this will work?
    ease: int  # 1-10: How easy is this to implement?

    @property
    def total(self) -> int:
        """Calculate total ICE score (Impact × Confidence × Ease)."""
        return self.impact * self.confidence * self.ease

    def validate(self) -> bool:
        """Validate that scores are in 1-10 range."""
        return all(1 <= score <= 10 for score in [self.impact, self.confidence, self.ease])


@dataclass
class ExperimentResults:
    """Results and metrics from experiment execution."""
    primary_metric: str
    primary_metric_value: Optional[float] = None
    baseline_value: Optional[float] = None
    change_percentage: Optional[float] = None
    statistical_significance: Optional[float] = None
    sample_size: Optional[int] = None
    duration_days: Optional[int] = None
    secondary_metrics: Dict[str, float] = field(default_factory=dict)
    notes: str = ""


@dataclass
class Experiment:
    """
    Growth experiment with hypothesis-driven structure.
    """
    # Core identification
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    title: str = ""

    # Hypothesis components
    hypothesis: str = ""  # Full hypothesis statement
    target_audience: str = ""
    proposed_change: str = ""
    expected_outcome: str = ""
    rationale: str = ""

    # ICE Scoring
    ice_score: Optional[ICEScore] = None

    # Categorization
    category: ExperimentCategory = ExperimentCategory.ACQUISITION
    tags: List[str] = field(default_factory=list)

    # Lifecycle
    status: ExperimentStatus = ExperimentStatus.BACKLOG
    created_at: datetime = field(default_factory=datetime.now)
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None

    # Execution details
    success_criteria: str = ""
    testing_method: str = ""
    target_sample_size: Optional[int] = None
    target_duration_days: Optional[int] = None

    # Results
    results: Optional[ExperimentResults] = None
    learnings: str = ""

    # Metadata
    owner: str = ""
    related_experiments: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict:
        """Convert experiment to dictionary for JSON export."""
        return {
            "id": self.id,
            "title": self.title,
            "hypothesis": self.hypothesis,
            "target_audience": self.target_audience,
            "proposed_change": self.proposed_change,
            "expected_outcome": self.expected_outcome,
            "rationale": self.rationale,
            "ice_score": {
                "impact": self.ice_score.impact,
                "confidence": self.ice_score.confidence,
                "ease": self.ice_score.ease,
                "total": self.ice_score.total
            } if self.ice_score else None,
            "category": self.category.value,
            "tags": self.tags,
            "status": self.status.value,
            "created_at": self.created_at.isoformat(),
            "started_at": self.started_at.isoformat() if self.started_at else None,
            "completed_at": self.completed_at.isoformat() if self.completed_at else None,
            "success_criteria": self.success_criteria,
            "testing_method": self.testing_method,
            "target_sample_size": self.target_sample_size,
            "target_duration_days": self.target_duration_days,
            "results": {
                "primary_metric": self.results.primary_metric,
                "primary_metric_value": self.results.primary_metric_value,
                "baseline_value": self.results.baseline_value,
                "change_percentage": self.results.change_percentage,
                "statistical_significance": self.results.statistical_significance,
                "sample_size": self.results.sample_size,
                "duration_days": self.results.duration_days,
                "secondary_metrics": self.results.secondary_metrics,
                "notes": self.results.notes
            } if self.results else None,
            "learnings": self.learnings,
            "owner": self.owner,
            "related_experiments": self.related_experiments
        }

    @classmethod
    def from_dict(cls, data: Dict) -> 'Experiment':
        """Create experiment from dictionary."""
        # Parse ICE score
        ice_score = None
        if data.get("ice_score"):
            ice_data = data["ice_score"]
            ice_score = ICEScore(
                impact=ice_data["impact"],
                confidence=ice_data["confidence"],
                ease=ice_data["ease"]
            )

        # Parse results
        results = None
        if data.get("results"):
            results_data = data["results"]
            results = ExperimentResults(
                primary_metric=results_data["primary_metric"],
                primary_metric_value=results_data.get("primary_metric_value"),
                baseline_value=results_data.get("baseline_value"),
                change_percentage=results_data.get("change_percentage"),
                statistical_significance=results_data.get("statistical_significance"),
                sample_size=results_data.get("sample_size"),
                duration_days=results_data.get("duration_days"),
                secondary_metrics=results_data.get("secondary_metrics", {}),
                notes=results_data.get("notes", "")
            )

        return cls(
            id=data.get("id", str(uuid.uuid4())),
            title=data.get("title", ""),
            hypothesis=data.get("hypothesis", ""),
            target_audience=data.get("target_audience", ""),
            proposed_change=data.get("proposed_change", ""),
            expected_outcome=data.get("expected_outcome", ""),
            rationale=data.get("rationale", ""),
            ice_score=ice_score,
            category=ExperimentCategory(data.get("category", "acquisition")),
            tags=data.get("tags", []),
            status=ExperimentStatus(data.get("status", "backlog")),
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.now(),
            started_at=datetime.fromisoformat(data["started_at"]) if data.get("started_at") else None,
            completed_at=datetime.fromisoformat(data["completed_at"]) if data.get("completed_at") else None,
            success_criteria=data.get("success_criteria", ""),
            testing_method=data.get("testing_method", ""),
            target_sample_size=data.get("target_sample_size"),
            target_duration_days=data.get("target_duration_days"),
            results=results,
            learnings=data.get("learnings", ""),
            owner=data.get("owner", ""),
            related_experiments=data.get("related_experiments", [])
        )
