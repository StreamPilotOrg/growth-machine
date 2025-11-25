---
description: Score experiment using ICE framework
argument-hint: [experiment-id]
allowed-tools: [Read, Write]
---

# Score Experiment with ICE Framework

Score a growth experiment using the ICE (Impact, Confidence, Ease) prioritization framework.

## ICE Framework

**Impact** (1-10): How much will this move the key metric?
- 1-3: Minor improvement to non-critical metrics
- 4-7: Noticeable improvement to important metrics
- 8-10: Significant improvement to North Star metrics

**Confidence** (1-10): How certain are we this will work?
- 1-3: Speculative, no supporting data
- 4-7: Some evidence from research or analogous experiments
- 8-10: Strong evidence from data, user research, or similar tests

**Ease** (1-10): How easy is this to implement?
- 1-3: Complex, requires significant resources (>2 days)
- 4-7: Moderate complexity (1-2 days)
- 8-10: Simple to implement (<1 day)

**Total ICE Score** = Impact × Confidence × Ease

## Process

1. **Load experiment**: Read the experiment from $1 (experiment ID)
   - Check `experiments/backlog/`, `experiments/pipeline/`, or `experiments/active/`

2. **Analyze experiment context**:
   - Review the hypothesis, rationale, and expected outcome
   - Consider the evidence provided
   - Evaluate implementation complexity

3. **Suggest scores** based on:
   - **Impact**: Expected metric change, North Star metric relevance
   - **Confidence**: Supporting data, user research, similar experiments
   - **Ease**: Estimated hours, resource requirements

4. **Interactive scoring**:
   - Present suggested scores with reasoning
   - Ask user to confirm or adjust each score (Impact, Confidence, Ease)
   - Explain the total ICE score

5. **Interpret the score**:
   - 700+: Critical Priority - implement immediately
   - 500-699: High Priority - strong candidate
   - 300-499: Medium Priority - good experiment
   - 150-299: Low Priority - consider if higher priority exhausted
   - <150: Very Low Priority - deprioritize

6. **Update experiment**:
   - Add ICE score to experiment JSON
   - If score is 300+, move to `experiments/pipeline/` and update status to "pipeline"
   - Otherwise keep in backlog

7. **Show prioritized view**:
   - List all scored experiments sorted by ICE score
   - Show where this experiment ranks

## Example Scoring

For "Add progress indicators to onboarding":
- **Impact: 7** - Activation is important, 15% increase is meaningful
- **Confidence: 6** - User research supports it, but not tested yet
- **Ease: 9** - Simple UI change, minimal development time
- **Total: 378** - Medium-High Priority

## Output Format

After scoring:
```
✓ Experiment scored: [title]

ICE Score Breakdown:
- Impact: [score]/10 - [reasoning]
- Confidence: [score]/10 - [reasoning]
- Ease: [score]/10 - [reasoning]

Total ICE Score: [total]
Priority: [priority level]
Recommendation: [recommendation]

Status: [updated status]
Location: experiments/[status]/[id].json

Pipeline Ranking: #[rank] of [total] scored experiments
```
