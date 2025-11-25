"""
JSON exporter for experiments.
"""
import json
from pathlib import Path
from typing import List, Union
from src.models.experiment import Experiment


class JSONExporter:
    """Export experiments to JSON format."""

    @staticmethod
    def export_single(experiment: Experiment, output_path: Union[str, Path]) -> None:
        """
        Export a single experiment to JSON file.

        Args:
            experiment: Experiment to export
            output_path: Path to output JSON file
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(experiment.to_dict(), f, indent=2, ensure_ascii=False)

    @staticmethod
    def export_multiple(experiments: List[Experiment], output_path: Union[str, Path]) -> None:
        """
        Export multiple experiments to JSON file.

        Args:
            experiments: List of experiments to export
            output_path: Path to output JSON file
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        data = {
            "experiments": [exp.to_dict() for exp in experiments],
            "total_count": len(experiments)
        }

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    @staticmethod
    def load_single(input_path: Union[str, Path]) -> Experiment:
        """
        Load a single experiment from JSON file.

        Args:
            input_path: Path to input JSON file

        Returns:
            Experiment object
        """
        with open(input_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        return Experiment.from_dict(data)

    @staticmethod
    def load_multiple(input_path: Union[str, Path]) -> List[Experiment]:
        """
        Load multiple experiments from JSON file.

        Args:
            input_path: Path to input JSON file

        Returns:
            List of Experiment objects
        """
        with open(input_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        experiments = []
        for exp_data in data.get("experiments", []):
            experiments.append(Experiment.from_dict(exp_data))

        return experiments
