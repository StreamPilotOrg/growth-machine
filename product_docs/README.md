# Product Documentation Folder

This folder should contain documentation about your SaaS product. Claude will read these files to understand your product context when generating growth experiment ideas.

## What to Include

### 1. Product Overview
- What does your product do?
- What problem does it solve?
- Who is your target audience?
- What makes it unique?

### 2. Features and Capabilities
- Core features list
- User workflows
- Key value propositions
- Feature adoption data (if available)

### 3. Target Audience
- Customer segments
- User personas
- Use cases
- Customer pain points

### 4. Current Metrics (if available)
- MRR/ARR
- Customer count
- Conversion rates
- Churn rate
- Key funnels (acquisition → activation → retention → revenue)

### 5. Known Challenges
- Where do users struggle?
- Common support questions
- Drop-off points in funnels
- Feature requests
- Competitive threats

### 6. Market and Competition
- Competitors
- Market positioning
- Pricing strategy
- Unique differentiators

## File Formats Accepted

- Markdown (.md)
- Text files (.txt)
- JSON (.json)
- Any plain text format

## Example Structure

```
product_docs/
├── product-overview.md
├── features.md
├── target-audience.md
├── metrics.json
├── user-personas.md
├── pain-points.md
└── competition.md
```

## Example Content

### product-overview.md
```markdown
# Product Name: TaskFlow

## What We Do
TaskFlow is a project management tool for remote teams that emphasizes async collaboration.

## Problem We Solve
Remote teams struggle with coordination across time zones. Traditional PM tools require synchronous meetings and real-time collaboration, creating bottlenecks.

## Solution
TaskFlow provides async-first workflows with context-rich updates, allowing teams to stay aligned without meetings.

## Target Users
- Remote-first companies (10-100 employees)
- Distributed engineering teams
- Async-first companies

## Pricing
- Free: Up to 5 users
- Pro: $12/user/month
- Enterprise: Custom pricing
```

### metrics.json
```json
{
  "mrr": 45000,
  "total_customers": 280,
  "trial_to_paid_rate": 0.14,
  "churn_rate_monthly": 0.042,
  "activation_rate": 0.65,
  "visitor_to_signup": 0.032
}
```

### pain-points.md
```markdown
# Known Pain Points

## From User Research

1. **Onboarding confusion** - 35% of users don't complete setup
   - Don't understand how to create first project
   - Unclear what features are available
   - Too many options overwhelm new users

2. **Feature discovery** - Low adoption of async video feature
   - Users don't know it exists
   - Not clear when to use it
   - Buried in settings menu

3. **Pricing objections** - Exit surveys show price concerns
   - Pro plan too expensive for small teams
   - No annual discount offered
   - Free plan too limited
```

## How Claude Uses This Information

When you run `/hypothesis-generate`, Claude will:
1. Read all files in this folder
2. Analyze your product, audience, and challenges
3. Generate contextual, relevant experiment ideas
4. Reference specific product details in hypotheses
5. Suggest experiments that address your actual pain points

## Tips for Best Results

✓ **Be specific:** Include concrete data and examples
✓ **Be honest:** Document real challenges and limitations
✓ **Be current:** Update as you learn from experiments
✓ **Be comprehensive:** More context = better experiment ideas

❌ **Don't:** Include sensitive data (API keys, customer PII, credentials)
❌ **Don't:** Include gigabytes of data (keep it focused and concise)
❌ **Don't:** Leave empty - at minimum, add a product overview

## Privacy Note

These files are used only by Claude Code locally for generating experiment ideas. They are not sent anywhere else. However, it's still good practice to avoid including:
- Customer personally identifiable information (PII)
- API keys or credentials
- Proprietary algorithms or source code
- Sensitive business information you wouldn't share with a consultant

## Getting Started

If you're not sure where to start, create a simple `overview.md` file with:
1. What your product does (2-3 sentences)
2. Who uses it (target audience)
3. One current challenge you want to address

That's enough for Claude to start generating relevant experiment ideas!
