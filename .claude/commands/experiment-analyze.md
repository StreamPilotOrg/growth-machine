---
description: Analyze experiment results and generate insights
argument-hint: [experiment-id or 'all']
allowed-tools: [Read, Write, Bash, Grep, Glob]
---

# Analyze Experiment Results

Analyze completed experiment results, generate insights, and suggest follow-up experiments.

## Process

1. **Load experiment(s)**:
   - If $1 is an experiment ID: Load that specific experiment
   - If $1 is "all": Load all completed experiments from `experiments/archive/`
   - If not specified: Ask user which experiment to analyze

2. **Validate experiment has results**:
   - Check that experiment status is "completed" or "archived"
   - Verify results data is present
   - Ensure baseline and result values exist

3. **Result Analysis**:

   **A. Outcome Classification:**
   - **Win**: Positive change with statistical significance ≥95%
   - **Loss**: Negative change with statistical significance ≥95%
   - **Inconclusive**: Statistical significance <95%
   - **Neutral**: Minimal change (< ±2%)

   **B. Impact Assessment:**
   - Compare actual vs expected outcome
   - Calculate impact on North Star metrics
   - Assess if hypothesis was validated

   **C. ICE Score Validation:**
   - Compare predicted vs actual impact
   - Evaluate confidence score accuracy
   - Assess ease score accuracy
   - Learn for future scoring

4. **Generate Insights**:

   **Key Questions:**
   - Did the experiment validate the hypothesis?
   - What was surprising?
   - What new questions does this raise?
   - What patterns emerge across related experiments?

   **For Wins:**
   - Should we scale this to 100% of users?
   - Can we amplify the winning element?
   - What related experiments should we run?

   **For Losses:**
   - What went wrong?
   - Was the hypothesis flawed or the execution?
   - Is there a pivot opportunity?

   **For Inconclusive:**
   - Was the sample size too small?
   - Was the duration too short?
   - Should we re-run with adjustments?

5. **Suggest Follow-up Experiments**:
   - Based on learnings, generate 2-3 follow-up experiment ideas
   - For each suggestion:
     - Draft hypothesis
     - Explain rationale
     - Suggest preliminary ICE scores

6. **Cross-experiment Analysis** (if analyzing multiple):
   - Identify patterns across experiments
   - Calculate success rate by category
   - Find highest-performing funnel stages
   - Analyze ICE score prediction accuracy

7. **Generate Report**:
   - Create detailed analysis in Markdown
   - Save to `experiments/archive/[id]_analysis.md`
   - Include visualizations (tables) of key metrics

## Example Analysis Output

```markdown
# Experiment Analysis: Add Progress Indicators to Onboarding

## Summary
- **Outcome:** Win ✓
- **Change:** +15.7% (baseline: 45.2% → result: 52.3%)
- **Statistical Significance:** 99%
- **Hypothesis Validated:** Yes

## Hypothesis Validation

**Original Hypothesis:**
"We believe that adding progress indicators to the onboarding flow for new trial users will result in a 15% increase in onboarding completion rate because user research shows confusion about remaining steps."

**Result:** The hypothesis was validated. We achieved +15.7% improvement, exceeding the 15% target.

## ICE Score Validation

| Component | Predicted | Actual | Accuracy |
|-----------|-----------|---------|----------|
| Impact | 7 | 8 | Good - slightly underestimated |
| Confidence | 6 | 8 | Good - had more evidence than expected |
| Ease | 9 | 9 | Accurate |

**Learning:** User research is a strong confidence indicator for UI/UX experiments.

## Key Insights

1. **Visual progress cues significantly reduce drop-off** - Users completed 15.7% more often when they could see remaining steps
2. **Biggest impact on step 3** - Drop-off reduced from 28% to 12% at the account setup step
3. **Secondary benefit**: Time-to-completion increased by 8% - users took more time but completed more often

## Recommendations

1. **Scale to 100%** - Roll out to all users immediately
2. **Apply pattern elsewhere** - Add progress indicators to other multi-step flows
3. **Follow-up experiments:**
   - Add estimated time remaining to progress bar
   - Test different progress indicator styles
   - Apply to checkout flow

## Follow-up Experiment Ideas

### 1. Add Time Estimates to Progress Indicators
- **Hypothesis:** We believe that adding estimated time remaining ("2 min remaining") to progress indicators for new trial users will result in an additional 8% increase in completion rate because users can better plan their time commitment.
- **Preliminary ICE:** Impact: 6, Confidence: 7, Ease: 9 (Total: 378)

### 2. Apply Progress Indicators to Checkout Flow
- **Hypothesis:** We believe that adding progress indicators to the checkout flow for purchasing users will result in a 10% increase in purchase completion rate because the pattern showed strong results in onboarding.
- **Preliminary ICE:** Impact: 8, Confidence: 8, Ease: 9 (Total: 576)
```

## Output Format

Display analysis summary and confirm report was saved to file.
