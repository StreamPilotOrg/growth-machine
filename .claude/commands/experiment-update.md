---
description: Update experiment status and add results
argument-hint: [experiment-id] [new-status]
allowed-tools: [Read, Write, Bash]
---

# Update Experiment Status and Results

Update an experiment's status, add results data, or modify experiment details.

## Valid Status Transitions

```
backlog → pipeline → active → completed → archived
         ↓          ↓        ↓
         archived   archived archived
```

## Process

1. **Load experiment**: Read the experiment from $1 (experiment ID)
   - Search across all status folders: backlog, pipeline, active, archive

2. **Determine update type**:
   - If $2 is provided and is a valid status: Status update
   - Otherwise: Ask user what to update (status, results, details)

3. **Status Update**:
   - Validate the status transition is allowed
   - Update timestamps:
     - `pipeline`: No timestamp change
     - `active`: Set `started_at` to current date
     - `completed`: Set `completed_at` to current date
   - Move file to appropriate folder
   - Update status in JSON

4. **Results Update** (when moving to completed):
   - Ask for primary metric name
   - Ask for baseline value
   - Ask for experiment result value
   - Calculate change percentage automatically
   - Ask for statistical significance (if known)
   - Ask for sample size
   - Ask for duration in days
   - Ask for any secondary metrics
   - Ask for result notes

5. **Add Learnings** (when in completed status):
   - Prompt user to document learnings
   - What worked? What didn't?
   - What would you do differently?
   - What new experiments does this suggest?

6. **Validate before saving**:
   - Check all required fields are present
   - Validate results data if provided
   - Ensure status is valid

7. **Update file**:
   - Save updated JSON to new location
   - Delete old file if location changed

## Examples

### Start Experiment
```
/experiment-update exp-001 active
```
Result: Moves from pipeline to active, sets started_at timestamp

### Complete with Results
```
/experiment-update exp-001 completed
```
Then guided through:
- Primary metric: onboarding_completion_rate
- Baseline: 45.2%
- Result: 52.3%
- Change: +15.7% (calculated automatically)
- Statistical significance: 99%
- Sample size: 1,247 users
- Duration: 14 days

### Update Details
```
/experiment-update exp-001
```
Then choose what to update: hypothesis, testing method, success criteria, etc.

## Output Format

After updating:
```
✓ Experiment updated: [title]

Changes:
- Status: [old] → [new]
- [other changes]

[If results added:]
Results Summary:
- [metric]: [baseline] → [result] ([change]%)
- Statistical significance: [value]%

Location: experiments/[status]/[id].json
```

## Validation Rules

- Cannot move to `active` without ICE score
- Cannot move to `completed` without results data
- Cannot move backwards (except to archived)
- Must have started_at before setting completed_at
