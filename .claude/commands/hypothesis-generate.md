---
description: Generate growth hypothesis ideas from product docs
argument-hint: [optional: category]
allowed-tools: [Read, Grep, Glob, Write]
---

# Generate Growth Hypothesis Ideas

Generate hypothesis-driven growth experiment ideas based on product documentation and growth best practices.

## Process

1. **Read Product Documentation**:
   - Scan all files in `product_docs/` folder
   - Extract key information:
     - Product description and value proposition
     - Target audience and customer segments
     - Current features and capabilities
     - Known pain points or challenges
     - Existing metrics or goals
     - Competition and market positioning

2. **Identify Growth Opportunities**:

   **Analyze each funnel stage:**
   - **Acquisition**: How do users discover the product?
   - **Activation**: What's the "aha moment"? How quickly do users reach it?
   - **Retention**: What brings users back? What causes churn?
   - **Revenue**: How do users upgrade or expand usage?
   - **Referral**: What motivates users to refer others?

3. **Generate Hypothesis Ideas**:

   For each opportunity, create a structured hypothesis using the template:
   ```
   We believe that [proposed change]
   for [target audience]
   will result in [expected outcome]
   because [rationale].

   We will have confidence when we see [success criteria] by [testing method].
   ```

4. **Apply Growth Frameworks**:

   Use proven growth patterns:
   - **Onboarding**: Progress indicators, interactive walkthroughs, empty states
   - **Social Proof**: Testimonials, user counts, case studies
   - **Urgency/Scarcity**: Limited offers, countdown timers
   - **Personalization**: Tailored experiences, segmented messaging
   - **Friction Reduction**: Fewer form fields, social login, auto-fill
   - **Feature Discovery**: Tooltips, announcements, empty state CTAs
   - **Re-engagement**: Email campaigns, push notifications
   - **Pricing**: Value-based, packaging, trial optimization

5. **Filter by Category** (if $1 provided):
   - Only generate ideas for the specified category
   - Categories: acquisition, activation, retention, revenue, referral

6. **Prioritize Ideas**:
   - Rank ideas by likely impact
   - Consider implementation complexity
   - Flag ideas with strong supporting evidence

7. **Present Ideas**:
   - Show 3-5 most promising hypothesis ideas
   - For each idea:
     - Full hypothesis statement
     - Category/funnel stage
     - Rationale with supporting evidence
     - Suggested testing method
     - Preliminary ICE score estimate
     - Related growth patterns/examples

8. **Offer to Create Experiments**:
   - Ask user which ideas to convert to experiments
   - Create experiment files for selected ideas
   - Automatically run `/experiment-create` for each

## Example Output

```markdown
# Growth Hypothesis Ideas for [Product Name]

Based on analysis of product documentation, here are 5 high-potential experiment ideas:

## 1. Interactive Product Tour for New Signups [ACTIVATION]

**Hypothesis:**
We believe that adding an interactive product tour highlighting the 3 core features
for new trial users within their first session
will result in a 25% increase in activation rate (completing first valuable action)
because product docs indicate users struggle to understand core capabilities initially.

We will have confidence when we see activation metrics by A/B testing for 2 weeks.

**Rationale:**
- Product docs mention "complex feature set" as a challenge
- Best practice: Interactive tours improve activation by 15-30% on average
- Target audience has clear segments: beginners vs power users

**Testing Method:** A/B test (50/50 split)

**Preliminary ICE Score:**
- Impact: 8 (Activation is North Star metric)
- Confidence: 7 (Industry benchmarks support this)
- Ease: 6 (Requires tour tool integration)
- **Total: 336 (Medium-High Priority)**

**Similar Success Stories:**
- Slack's interactive onboarding increased activation by 30%
- Asana's guided setup improved completion by 25%

---

## 2. Add Social Proof to Pricing Page [ACQUISITION → REVENUE]

**Hypothesis:**
We believe that adding customer logos and "10,000+ companies trust us" banner to the pricing page
for visitors viewing pricing
will result in a 12% increase in free trial signups
because social proof reduces perceived risk for B2B buyers.

We will have confidence when we see signup conversion rate by A/B testing for 3 weeks.

**Rationale:**
- Product docs show B2B SaaS targeting enterprise
- Social proof increases B2B conversions by 10-15% on average
- Low implementation complexity

**Testing Method:** A/B test on pricing page

**Preliminary ICE Score:**
- Impact: 7 (Directly affects acquisition)
- Confidence: 8 (Strong evidence for B2B social proof)
- Ease: 9 (Simple design change)
- **Total: 504 (High Priority)**

---

[Continue with 3-5 ideas...]

## Recommendations

Based on preliminary ICE scores:
1. **Immediate:** Social proof on pricing page (504)
2. **High Priority:** Interactive product tour (336)
3. **Consider:** [Other ideas...]

Would you like to create experiments for any of these ideas?
```

## Notes

- If `product_docs/` is empty, provide general SaaS growth patterns and ask user to add product context
- Reference specific product details from documentation
- Ground hypotheses in actual product characteristics
- Suggest realistic, testable ideas (not major redesigns)
