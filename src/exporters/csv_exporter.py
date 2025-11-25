"""
CSV exporter for experiments - optimized for Google Sheets import.
"""
import csv
from pathlib import Path
from typing import List, Union
from src.models.experiment import Experiment


class CSVExporter:
    """Export experiments to CSV format for spreadsheet import."""

    # Column headers for CSV export
    HEADERS = [
        "ID",
        "Title",
        "Status",
        "Category",
        "Hypothesis",
        "Target Audience",
        "Proposed Change",
        "Expected Outcome",
        "Rationale",
        "ICE Impact",
        "ICE Confidence",
        "ICE Ease",
        "ICE Total Score",
        "Success Criteria",
        "Testing Method",
        "Created Date",
        "Started Date",
        "Completed Date",
        "Primary Metric",
        "Baseline Value",
        "Result Value",
        "Change %",
        "Statistical Significance",
        "Sample Size",
        "Duration Days",
        "Learnings",
        "Tags",
        "Owner"
    ]

    @staticmethod
    def export(experiments: List[Experiment], output_path: Union[str, Path]) -> None:
        """
        Export experiments to CSV file.

        Args:
            experiments: List of experiments to export
            output_path: Path to output CSV file
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with open(output_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(CSVExporter.HEADERS)

            for exp in experiments:
                writer.writerow(CSVExporter._experiment_to_row(exp))

    @staticmethod
    def _experiment_to_row(experiment: Experiment) -> List[str]:
        """Convert experiment to CSV row."""
        row = [
            experiment.id,
            experiment.title,
            experiment.status.value,
            experiment.category.value,
            experiment.hypothesis,
            experiment.target_audience,
            experiment.proposed_change,
            experiment.expected_outcome,
            experiment.rationale,
            # ICE Scores
            experiment.ice_score.impact if experiment.ice_score else "",
            experiment.ice_score.confidence if experiment.ice_score else "",
            experiment.ice_score.ease if experiment.ice_score else "",
            experiment.ice_score.total if experiment.ice_score else "",
            # Execution details
            experiment.success_criteria,
            experiment.testing_method,
            # Dates
            experiment.created_at.strftime("%Y-%m-%d") if experiment.created_at else "",
            experiment.started_at.strftime("%Y-%m-%d") if experiment.started_at else "",
            experiment.completed_at.strftime("%Y-%m-%d") if experiment.completed_at else "",
            # Results
            experiment.results.primary_metric if experiment.results else "",
            experiment.results.baseline_value if experiment.results else "",
            experiment.results.primary_metric_value if experiment.results else "",
            experiment.results.change_percentage if experiment.results else "",
            experiment.results.statistical_significance if experiment.results else "",
            experiment.results.sample_size if experiment.results else "",
            experiment.results.duration_days if experiment.results else "",
            # Learnings and metadata
            experiment.learnings,
            ", ".join(experiment.tags),
            experiment.owner
        ]
        return row

    @staticmethod
    def export_summary(experiments: List[Experiment], output_path: Union[str, Path]) -> None:
        """
        Export a summary view with key information only.

        Args:
            experiments: List of experiments to export
            output_path: Path to output CSV file
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        headers = [
            "Title",
            "Status",
            "Category",
            "ICE Score",
            "Expected Outcome",
            "Primary Metric",
            "Result",
            "Change %"
        ]

        with open(output_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(headers)

            for exp in experiments:
                row = [
                    exp.title,
                    exp.status.value,
                    exp.category.value,
                    exp.ice_score.total if exp.ice_score else "",
                    exp.expected_outcome,
                    exp.results.primary_metric if exp.results else "",
                    exp.results.primary_metric_value if exp.results else "",
                    exp.results.change_percentage if exp.results else ""
                ]
                writer.writerow(row)
