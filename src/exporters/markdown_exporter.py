"""
Markdown exporter for experiments - human-readable format.
"""
from pathlib import Path
from typing import List, Union
from src.models.experiment import Experiment, ExperimentStatus


class MarkdownExporter:
    """Export experiments to Markdown format for documentation."""

    @staticmethod
    def export_single(experiment: Experiment, output_path: Union[str, Path]) -> None:
        """
        Export a single experiment to Markdown file.

        Args:
            experiment: Experiment to export
            output_path: Path to output Markdown file
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        content = MarkdownExporter._format_experiment(experiment)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)

    @staticmethod
    def export_multiple(
        experiments: List[Experiment],
        output_path: Union[str, Path],
        group_by_status: bool = True
    ) -> None:
        """
        Export multiple experiments to Markdown file.

        Args:
            experiments: List of experiments to export
            output_path: Path to output Markdown file
            group_by_status: Whether to group experiments by status
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        content = ["# Growth Experiments\n"]

        if group_by_status:
            # Group by status
            by_status = {}
            for exp in experiments:
                status = exp.status.value
                if status not in by_status:
                    by_status[status] = []
                by_status[status].append(exp)

            # Write each group
            for status in ["active", "pipeline", "backlog", "completed", "archived"]:
                if status in by_status:
                    content.append(f"\n## {status.title()} Experiments\n")
                    for exp in by_status[status]:
                        content.append(MarkdownExporter._format_experiment_summary(exp))
                        content.append("\n---\n")
        else:
            for exp in experiments:
                content.append(MarkdownExporter._format_experiment_summary(exp))
                content.append("\n---\n")

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write("\n".join(content))

    @staticmethod
    def _format_experiment(experiment: Experiment) -> str:
        """Format a single experiment as detailed Markdown."""
        lines = [
            f"# {experiment.title}\n",
            f"**Status:** {experiment.status.value}  ",
            f"**Category:** {experiment.category.value}  ",
            f"**Created:** {experiment.created_at.strftime('%Y-%m-%d') if experiment.created_at else 'N/A'}  ",
        ]

        if experiment.owner:
            lines.append(f"**Owner:** {experiment.owner}  ")

        if experiment.tags:
            lines.append(f"**Tags:** {', '.join(experiment.tags)}  ")

        lines.append("\n## Hypothesis\n")
        lines.append(experiment.hypothesis if experiment.hypothesis else "_No hypothesis defined_")

        lines.append("\n### Components\n")
        lines.append(f"- **Target Audience:** {experiment.target_audience or 'N/A'}")
        lines.append(f"- **Proposed Change:** {experiment.proposed_change or 'N/A'}")
        lines.append(f"- **Expected Outcome:** {experiment.expected_outcome or 'N/A'}")
        lines.append(f"- **Rationale:** {experiment.rationale or 'N/A'}")

        # ICE Score
        if experiment.ice_score:
            lines.append("\n## ICE Score\n")
            lines.append(f"| Impact | Confidence | Ease | **Total** |")
            lines.append(f"|--------|-----------|------|-----------|")
            lines.append(
                f"| {experiment.ice_score.impact} | "
                f"{experiment.ice_score.confidence} | "
                f"{experiment.ice_score.ease} | "
                f"**{experiment.ice_score.total}** |"
            )

        # Execution Details
        lines.append("\n## Execution Plan\n")
        lines.append(f"- **Success Criteria:** {experiment.success_criteria or 'N/A'}")
        lines.append(f"- **Testing Method:** {experiment.testing_method or 'N/A'}")
        if experiment.target_sample_size:
            lines.append(f"- **Target Sample Size:** {experiment.target_sample_size}")
        if experiment.target_duration_days:
            lines.append(f"- **Target Duration:** {experiment.target_duration_days} days")

        # Results
        if experiment.results:
            lines.append("\n## Results\n")
            lines.append(f"- **Primary Metric:** {experiment.results.primary_metric}")
            if experiment.results.baseline_value is not None:
                lines.append(f"- **Baseline:** {experiment.results.baseline_value}")
            if experiment.results.primary_metric_value is not None:
                lines.append(f"- **Result:** {experiment.results.primary_metric_value}")
            if experiment.results.change_percentage is not None:
                lines.append(f"- **Change:** {experiment.results.change_percentage:+.2f}%")
            if experiment.results.statistical_significance is not None:
                lines.append(f"- **Statistical Significance:** {experiment.results.statistical_significance:.2f}%")
            if experiment.results.sample_size:
                lines.append(f"- **Sample Size:** {experiment.results.sample_size}")
            if experiment.results.duration_days:
                lines.append(f"- **Duration:** {experiment.results.duration_days} days")

            if experiment.results.secondary_metrics:
                lines.append("\n### Secondary Metrics\n")
                for metric, value in experiment.results.secondary_metrics.items():
                    lines.append(f"- **{metric}:** {value}")

            if experiment.results.notes:
                lines.append(f"\n**Notes:** {experiment.results.notes}")

        # Learnings
        if experiment.learnings:
            lines.append("\n## Learnings\n")
            lines.append(experiment.learnings)

        return "\n".join(lines)

    @staticmethod
    def _format_experiment_summary(experiment: Experiment) -> str:
        """Format experiment as brief summary."""
        lines = [
            f"### {experiment.title}\n",
            f"**Status:** {experiment.status.value} | "
            f"**Category:** {experiment.category.value}"
        ]

        if experiment.ice_score:
            lines.append(f" | **ICE Score:** {experiment.ice_score.total}")

        lines.append(f"\n**Expected Outcome:** {experiment.expected_outcome or 'N/A'}")

        if experiment.results and experiment.results.change_percentage is not None:
            lines.append(
                f"\n**Result:** {experiment.results.change_percentage:+.2f}% "
                f"change in {experiment.results.primary_metric}"
            )

        return "\n".join(lines)

    @staticmethod
    def export_pipeline_view(experiments: List[Experiment], output_path: Union[str, Path]) -> None:
        """
        Export prioritized pipeline view with experiments sorted by ICE score.

        Args:
            experiments: List of experiments to export
            output_path: Path to output Markdown file
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        # Filter and sort by ICE score
        scored = [exp for exp in experiments if exp.ice_score is not None]
        scored.sort(key=lambda exp: exp.ice_score.total, reverse=True)

        content = [
            "# Growth Experiment Pipeline\n",
            "*Prioritized by ICE Score*\n",
            f"| # | Title | Status | Category | Impact | Confidence | Ease | **ICE Score** |",
            f"|---|-------|--------|----------|--------|-----------|------|---------------|"
        ]

        for i, exp in enumerate(scored, 1):
            content.append(
                f"| {i} | {exp.title} | {exp.status.value} | {exp.category.value} | "
                f"{exp.ice_score.impact} | {exp.ice_score.confidence} | {exp.ice_score.ease} | "
                f"**{exp.ice_score.total}** |"
            )

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write("\n".join(content))
