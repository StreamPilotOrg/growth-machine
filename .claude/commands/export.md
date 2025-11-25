---
description: Export experiments to CSV, JSON, or Markdown
argument-hint: [format] [optional: filter]
allowed-tools: [Read, Write, Bash, Glob]
---

# Export Experiments

Export experiments to various formats for analysis, sharing, or import to other tools.

## Supported Formats

- **csv**: Optimized for Google Sheets, Excel
- **json**: Structured data for APIs, databases
- **markdown**: Human-readable documentation
- **pipeline**: Prioritized markdown view sorted by ICE score
- **summary**: Condensed CSV with key metrics only

## Process

1. **Determine format**: Use $1 or ask user
   - Valid formats: csv, json, markdown, pipeline, summary

2. **Determine filter** (optional $2):
   - `all`: All experiments (default)
   - `backlog`: Only backlog experiments
   - `pipeline`: Only pipeline experiments
   - `active`: Only active experiments
   - `completed`: Only completed experiments
   - `archived`: Only archived experiments
   - `scored`: Only experiments with ICE scores
   - `category:acquisition`: Filter by category

3. **Load experiments**:
   - Based on filter, scan appropriate folders
   - Parse JSON files using experiment model
   - Collect all matching experiments

4. **Sort and organize**:
   - For pipeline view: Sort by ICE score (descending)
   - For status-based: Sort by created date
   - For summary: Sort by ICE score

5. **Generate output file**:
   - Create `exports/` folder if not exists
   - Generate filename: `experiments_[format]_[timestamp].[ext]`
   - Use appropriate exporter from `src/exporters/`

6. **Provide download instructions**:
   - Show file path
   - For CSV: Explain how to import to Google Sheets
   - For JSON: Show structure example
   - For Markdown: Explain viewing options

## Export Formats

### CSV Format
Columns: ID, Title, Status, Category, Hypothesis, Target Audience, Proposed Change, Expected Outcome, Rationale, ICE Impact, ICE Confidence, ICE Ease, ICE Total Score, Success Criteria, Testing Method, Created Date, Started Date, Completed Date, Primary Metric, Baseline Value, Result Value, Change %, Statistical Significance, Sample Size, Duration Days, Learnings, Tags, Owner

### JSON Format
```json
{
  "experiments": [
    {
      "id": "exp-001",
      "title": "...",
      "hypothesis": "...",
      ...
    }
  ],
  "total_count": 10
}
```

### Markdown Format
Human-readable with sections for each experiment, grouped by status

### Pipeline Format
Table sorted by ICE score with columns: Rank, Title, Status, Category, ICE Score components

### Summary Format
Condensed CSV: Title, Status, Category, ICE Score, Expected Outcome, Result, Change %

## Examples

### Export all to CSV
```
/export csv
```
Output: `exports/experiments_csv_2025-11-25.csv`

### Export pipeline to Markdown
```
/export markdown pipeline
```
Output: `exports/experiments_pipeline_2025-11-25.md`

### Export completed for analysis
```
/export json completed
```
Output: `exports/experiments_completed_2025-11-25.json`

### Export acquisition experiments
```
/export csv category:acquisition
```
Output: `exports/experiments_acquisition_2025-11-25.csv`

## Output Format

```
✓ Exported [count] experiments to [format]

File: exports/experiments_[filter]_[timestamp].[ext]
Size: [file size]

[Format-specific instructions]

For Google Sheets:
1. Open Google Sheets
2. File → Import
3. Upload this file
4. Select "Insert new sheet"

Quick stats:
- Total experiments: [count]
- By status: [breakdown]
- Average ICE score: [avg]
- Experiments with results: [count]
```

## Statistics to Include

When exporting, also show:
- Total experiments by status
- Average ICE score
- Win rate (for completed experiments)
- Most common category
- Experiments per month

## File Management

- Create `exports/` folder if it doesn't exist
- Add timestamp to prevent overwriting
- Keep last 10 exports, delete older ones
- Add exports/ to .gitignore if not already there
