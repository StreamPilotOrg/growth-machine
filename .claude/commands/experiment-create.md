---
description: Create a new growth experiment with hypothesis
argument-hint: [experiment title]
allowed-tools: [Read, Write, Bash, Grep, Glob]
---

# Create New Growth Experiment

Create a new growth experiment following hypothesis-driven framework.

## Process

1. **Read product documentation** from `product_docs/` folder to understand the SaaS product context

2. **Interactive hypothesis building**:
   - Ask the user for the experiment title: $ARGUMENTS (if not provided)
   - Ask which funnel stage this targets: acquisition, activation, retention, revenue, or referral
   - Guide the user through creating a structured hypothesis:
     - What is the proposed change/solution?
     - Who is the target audience/segment?
     - What is the expected outcome? (be specific with metrics)
     - Why do we believe this will work? (rationale/evidence)
     - How will we measure success?
     - What testing method will we use?

3. **Generate full hypothesis** using the template:
   ```
   We believe that [proposed change]
   for [target audience]
   will result in [expected outcome]
   because [rationale].

   We will have confidence to proceed when we see [success criteria] by [testing method].
   ```

4. **Create experiment file**:
   - Generate a unique ID for the experiment
   - Create JSON file in `experiments/backlog/` directory
   - Use the experiment data model structure from `src/models/experiment.py`
   - Set status to "backlog"
   - Set created_at to current timestamp

5. **Validate the experiment**:
   - Ensure all required fields are present
   - Check hypothesis quality using guidelines
   - Provide feedback if improvements are needed

6. **Next steps**:
   - Inform the user the experiment has been created
   - Suggest running `/experiment-score` to prioritize with ICE framework
   - Show the experiment ID and file path

## Example

If user provides: "Improve onboarding completion rate"

You should guide them to create:
```json
{
  "id": "exp-001",
  "title": "Improve onboarding completion rate",
  "hypothesis": "We believe that adding progress indicators to the onboarding flow for new trial users will result in a 15% increase in onboarding completion rate because user research shows confusion about remaining steps. We will have confidence when we see completion rate metrics by A/B testing for 2 weeks.",
  "target_audience": "new trial users",
  "proposed_change": "adding progress indicators to the onboarding flow",
  "expected_outcome": "15% increase in onboarding completion rate",
  "rationale": "user research shows confusion about remaining steps",
  "category": "activation",
  "status": "backlog",
  "success_criteria": "completion rate metrics",
  "testing_method": "A/B testing for 2 weeks"
}
```

## Output Format

After creating the experiment, display:
- ✓ Experiment created: [title]
- ID: [experiment-id]
- Location: experiments/backlog/[id].json
- Status: backlog
- Next: Run `/experiment-score [id]` to prioritize
