# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Growth Machine** is a Claude-powered system for managing SaaS growth experiments using hypothesis-driven development and the ICE (Impact, Confidence, Ease) prioritization framework.

**Purpose:** Research, generate, evaluate, execute, and track growth experiments for SaaS products with a focus on structured experimentation and continuous learning.

**Tech Stack:** Python 3.x with JSON-based data storage (no external integrations)

## Project Architecture

### High-Level Structure

```
Growth machine/
├── .claude/              # Claude Code configuration
│   ├── commands/         # Slash commands for user interaction
│   └── skills/          # Autonomous Claude skills
├── src/                 # Core Python modules
│   ├── models/          # Data models (Experiment, Hypothesis, Metrics)
│   ├── scoring/         # ICE framework scoring logic
│   ├── exporters/       # CSV, JSON, Markdown export utilities
│   └── utils/           # Validation and helper functions
├── experiments/         # Experiment data storage (JSON files)
│   ├── backlog/        # Unscored experiment ideas
│   ├── pipeline/       # Prioritized experiments (ICE score ≥ 300)
│   ├── active/         # Currently running experiments
│   └── archive/        # Completed experiments with results
├── templates/          # Templates for experiments and hypotheses
├── product_docs/       # User-provided product documentation
└── exports/            # Generated export files
```

### Core Data Models

**Experiment Model** (`src/models/experiment.py`)
- Complete experiment lifecycle tracking
- Hypothesis components (proposed change, target audience, expected outcome, rationale)
- ICE scoring (Impact, Confidence, Ease)
- Status transitions: backlog → pipeline → active → completed → archived
- Results tracking with statistical significance
- Learnings and follow-up suggestions

**Hypothesis Model** (`src/models/hypothesis.py`)
- Structured hypothesis components following template:
  ```
  We believe that [change] for [audience]
  will result in [outcome] because [rationale].
  We will have confidence when we see [criteria] by [method].
  ```
- Validation logic for hypothesis quality
- Pre-built templates for common growth scenarios

**Metrics Model** (`src/models/metrics.py`)
- SaaS KPI calculations: MRR, ARR, churn, LTV, CAC, NRR
- Conversion funnel metrics
- Health checks against industry benchmarks
- Metric relationship tracking

### Experiment Lifecycle

```
1. BACKLOG: Raw experiment idea created
   ↓
2. SCORED: ICE framework applied
   ↓ (if score ≥ 300)
3. PIPELINE: Prioritized queue
   ↓
4. ACTIVE: Experiment running
   ↓
5. COMPLETED: Results captured
   ↓
6. ARCHIVED: Analysis complete, learnings documented
```

### ICE Framework

**Scoring Scale:** 1-10 for each component
- **Impact:** How much will this move the key metric?
- **Confidence:** How certain are we this will work?
- **Ease:** How easy is this to implement?

**Total Score:** Impact × Confidence × Ease

**Prioritization:**
- 700+: Critical Priority
- 500-699: High Priority
- 300-499: Medium Priority
- <300: Low Priority (stays in backlog)

## Common Commands

### Experiment Workflow

```bash
# Generate hypothesis ideas from product docs
/hypothesis-generate [optional: category]

# Create new experiment
/experiment-create [optional: title]

# Score experiment with ICE framework
/experiment-score [experiment-id]

# Update experiment status or add results
/experiment-update [experiment-id] [optional: new-status]

# Analyze completed experiment
/experiment-analyze [experiment-id or 'all']

# Export experiments to various formats
/export [format] [optional: filter]
# Formats: csv, json, markdown, pipeline, summary
# Filters: all, backlog, pipeline, active, completed, category:acquisition
```

### Python Usage

```python
# Load an experiment
from src.models.experiment import Experiment
from src.exporters.json_exporter import JSONExporter

experiment = JSONExporter.load_single("experiments/pipeline/exp-001.json")

# Score an experiment
from src.scoring.ice_framework import ICEScorer

ice_score = ICEScorer.calculate_score(impact=8, confidence=7, ease=9)
experiment = ICEScorer.score_experiment(experiment, impact=8, confidence=7, ease=9)

# Prioritize multiple experiments
experiments = [exp1, exp2, exp3]
prioritized = ICEScorer.prioritize_experiments(experiments)

# Export to CSV
from src.exporters.csv_exporter import CSVExporter
CSVExporter.export(experiments, "exports/experiments.csv")

# Calculate SaaS metrics
from src.models.metrics import SaaSMetrics

metrics = SaaSMetrics(
    mrr=45000,
    churn_rate=3.2,
    customer_acquisition_cost=1200,
    customer_lifetime_value=4500
)

# Check metric health
health = metrics.health_check()  # Returns status for each metric
```

## Code Patterns and Conventions

### Data Persistence
- All experiments stored as JSON files in `experiments/` folders
- File naming: `{experiment-id}.json`
- When status changes, move file to appropriate folder
- Analysis reports saved as `{experiment-id}_analysis.md`

### Status Transitions
- Files physically move between folders when status changes
- Always update `status` field in JSON when moving
- Set timestamps: `started_at` when moving to active, `completed_at` when completing

### Validation
- Always validate experiments before status transitions
- Use `ExperimentValidator` from `src/utils/validators.py`
- Cannot move to `active` without ICE score
- Cannot move to `completed` without results data

### Export Formats
- **CSV**: Optimized for Google Sheets with flat structure
- **JSON**: Full nested structure with all data
- **Markdown**: Human-readable documentation format

## Claude Skills

**ice-scorer** - Automatically scores experiments using ICE framework
- Activates when experiments are created
- Analyzes hypothesis quality and complexity
- Provides scoring suggestions with reasoning

**experiment-analyzer** - Analyzes completed experiments
- Classifies results: Win/Loss/Inconclusive/Neutral
- Validates hypothesis against outcomes
- Generates insights and follow-up experiment ideas
- Creates detailed analysis reports

**metrics-calculator** - Calculates SaaS growth metrics
- Computes MRR, ARR, churn, LTV, CAC, NRR
- Provides health checks against benchmarks
- Explains metric relationships
- Assesses experiment impact on metrics

## Development Notes

### Adding New Experiment Categories
- Update `ExperimentCategory` enum in `src/models/experiment.py`
- Add corresponding templates in `src/models/hypothesis.py`
- Update slash command descriptions

### Modifying ICE Scoring
- Core logic in `src/scoring/ice_framework.py`
- Guidelines defined in `ICEScorer` class constants
- Update skill in `.claude/skills/ice-scorer/SKILL.md` to match

### Custom Export Formats
- Create new exporter in `src/exporters/`
- Implement `export()` method
- Add format option to `/export` command

### Experiment Schema Changes
- Update `Experiment` dataclass in `src/models/experiment.py`
- Update `to_dict()` and `from_dict()` methods
- Migrate existing experiment JSON files
- Update CSV export headers if needed

## Important Patterns

### When Creating Experiments
1. Always read `product_docs/` for context
2. Use hypothesis template format
3. Validate hypothesis quality
4. Suggest ICE scores based on analysis
5. Save to `experiments/backlog/` initially

### When Scoring Experiments
1. Analyze hypothesis components
2. Apply ICE guidelines consistently
3. Provide detailed reasoning for each score
4. Move to pipeline if score ≥ 300
5. Show prioritized ranking

### When Analyzing Results
1. Classify outcome (Win/Loss/Inconclusive/Neutral)
2. Validate hypothesis against results
3. Compare predicted vs actual ICE scores
4. Generate 2-3 follow-up experiment ideas
5. Create detailed markdown report
6. Update experiment JSON with learnings

### When Exporting
1. Ask for format preference if not specified
2. Filter experiments based on criteria
3. Sort appropriately (by ICE score for pipeline view)
4. Add timestamp to filename
5. Provide import instructions for target tool

## File Organization

### Experiments Storage
- Use experiment ID as filename: `exp-001.json`, `exp-002.json`
- Generate unique IDs (can use UUID or incremental)
- Keep experiments in appropriate status folder
- Don't duplicate files across folders

### Product Documentation
- Users add their product docs to `product_docs/`
- Can be any text-based format (md, txt, json)
- Read all files when generating hypotheses
- Reference specific product details in experiments

### Exports
- Save to `exports/` folder
- Filename format: `experiments_{filter}_{timestamp}.{ext}`
- Keep last 10 exports, delete older
- Add `exports/` to .gitignore

## Error Handling

### Missing Experiment
- Search across all status folders
- Provide helpful message with search locations
- Suggest listing available experiments

### Invalid Status Transition
- Check valid transitions before moving
- Explain why transition is not allowed
- Suggest what needs to be done first

### Missing Required Data
- Validate before status transitions
- List specific missing fields
- Provide guidance on what to add

### Validation Failures
- Use validators from `src/utils/validators.py`
- Return clear error messages
- Suggest fixes for common issues

## Industry Benchmarks (Reference)

### SaaS Metrics (2025)
- **Monthly Churn:** 3.5% average (B2B SaaS)
- **NRR:** 120%+ is excellent
- **LTV:CAC Ratio:** 3:1 minimum
- **CAC Payback:** <12 months ideal
- **MRR Growth:** 10-20% monthly is strong

### Experiment Success Rates
- Typical win rate: 10-30% of experiments
- High ICE scores (>500) have better success rates
- Activation experiments typically have highest success rate
- Most experiments need 2+ weeks for statistical significance

## Tips for Users

1. **Start with product docs** - Better context = better experiment ideas
2. **Use ICE framework consistently** - Enables accurate prioritization
3. **Document learnings** - Builds institutional knowledge
4. **Run experiments quickly** - Keep under 2 weeks when possible
5. **Validate hypotheses** - Even "failures" teach us something
6. **Follow up on wins** - Scale successful experiments
7. **Export regularly** - Keep stakeholders informed

## Future Enhancements

Potential areas for expansion:
- Statistical significance calculator
- Experiment calendar/timeline view
- Integration with analytics platforms
- Automated experiment tracking
- Collaboration features (multi-user)
- Machine learning for ICE score suggestions
- Experiment templates library
