# Message Analyzer Agent System

A Claude Code agent system for analyzing HTML message exports (Telegram, WhatsApp, Discord, etc.) to extract insights, sentiment, competitive intelligence, and GTM opportunities.

## Directory Structure

```
.claude/
├── agents/
│   └── message-analyzer.md          # Main agent definition
├── skills/
│   ├── search-messages.md           # Search for terms/topics
│   ├── sentiment-analysis.md        # Analyze sentiment and tone
│   ├── competitive-intel.md         # Extract competitive insights
│   ├── gtm-insights.md              # Generate GTM strategy
│   └── conversation-patterns.md     # Identify patterns and themes
└── README.md                        # This file

../
├── search_tailscale.py              # Search script for Tailscale
├── search_networking.py             # Enhanced search with filtering
├── message_analyzer_lib.py          # Python analysis library
└── messages*.html                   # Message export files
```

## Quick Start

### 1. Run a Search

First, search for topics in your message exports:

```bash
# Search for networking terms
python3 search_networking.py

# Results saved to: networking_search_results/
```

### 2. Analyze with Agent

In Claude Code, invoke the message analyzer agent:

```
@message-analyzer analyze the Tailscale discussions and give me GTM insights
```

The agent will:
1. Load search results from `networking_search_results/`
2. Invoke relevant skills (sentiment-analysis, competitive-intel, gtm-insights)
3. Synthesize findings into actionable recommendations

## Available Skills

### 🔍 search-messages

Search for specific terms across message exports.

**Usage:**
```
Use the search-messages skill to find all mentions of "tailscale" and "headscale"
```

**Outputs:**
- Term frequency analysis
- Date range of conversations
- Top conversations ranked by relevance

### 😊 sentiment-analysis

Analyze emotional tone and user attitudes.

**Usage:**
```
Use sentiment-analysis skill on the tailscale_search_results to understand user sentiment
```

**Outputs:**
- Overall sentiment (positive/neutral/negative percentages)
- Key themes with examples
- User journey sentiment breakdown
- Advocacy vs detractor analysis

### 🎯 competitive-intel

Extract competitive positioning insights.

**Usage:**
```
Use competitive-intel skill to compare Tailscale vs WireGuard and ZeroTier
```

**Outputs:**
- Competitive mention analysis
- Feature comparison matrix
- Win/loss analysis with evidence
- Positioning opportunities
- User language recommendations

### 📈 gtm-insights

Generate go-to-market strategy recommendations.

**Usage:**
```
Use gtm-insights skill to create a GTM strategy for targeting self-hosters
```

**Outputs:**
- ICP segments with personas
- Positioning recommendations
- Messaging framework
- Channel strategy
- Content roadmap
- 30/60/90 day plan

### 🔎 conversation-patterns

Identify recurring patterns and themes.

**Usage:**
```
Use conversation-patterns skill to find pain points and feature requests
```

**Outputs:**
- Pain point patterns
- Feature request patterns
- Success stories
- Workarounds (product gaps)
- Temporal evolution analysis

## Python Analysis Library

### Using message_analyzer_lib.py

```python
from message_analyzer_lib import MessageAnalyzer

# Load results
analyzer = MessageAnalyzer('networking_search_results/')

# Get summary stats
stats = analyzer.get_summary_stats()
print(f"Found {stats['total_occurrences']} occurrences")

# Extract insights
pain_points = analyzer.extract_pain_points()
feature_requests = analyzer.extract_feature_requests()
success_stories = analyzer.extract_success_stories()

# Generate full report
report = analyzer.generate_report('analysis_report.json')
```

### Command Line Usage

```bash
# Generate analysis report
python3 message_analyzer_lib.py networking_search_results/ report.json

# View summary
python3 message_analyzer_lib.py networking_search_results/
```

## Example Workflows

### Workflow 1: Competitive Analysis

```bash
# Step 1: Search for product and competitors
python3 search_networking.py  # Already configured with networking terms

# Step 2: Analyze in Claude Code
@message-analyzer use competitive-intel skill to analyze Tailscale positioning
```

Expected output:
- Competitive mention breakdown
- Win/loss themes
- Positioning gaps
- Actionable recommendations

### Workflow 2: User Sentiment Analysis

```bash
# Step 1: Search for specific product
# Modify SEARCH_TERMS in search_networking.py to focus on one product

# Step 2: Analyze sentiment
@message-analyzer use sentiment-analysis skill on the results
```

Expected output:
- Sentiment percentages
- Top positive and negative themes
- User journey sentiment
- Recommendations for addressing negativity

### Workflow 3: GTM Strategy Development

```bash
# Step 1: Comprehensive search
python3 search_networking.py

# Step 2: Full GTM analysis
@message-analyzer use all relevant skills to create a GTM strategy for targeting self-hosters

# The agent will:
# 1. Run search-messages (or use existing results)
# 2. Run sentiment-analysis
# 3. Run competitive-intel
# 4. Run gtm-insights
# 5. Synthesize into comprehensive strategy
```

Expected output:
- ICP segments
- Positioning framework
- Messaging recommendations
- Channel strategy
- Content roadmap
- 30/60/90 day execution plan

### Workflow 4: Product Feedback Loop

```bash
# Find pain points and feature requests
@message-analyzer use conversation-patterns skill to identify product gaps
```

Expected output:
- Top pain points with severity
- Feature requests (explicit + implicit)
- Workarounds indicating gaps
- Prioritized product recommendations

## Customizing Search Terms

Edit `search_networking.py` to customize search terms:

```python
SEARCH_TERMS = [
    ('tailscale', False),
    ('your-product', False),
    ('competitor-name', False),
    # Add more terms...
]
```

Options:
- `False`: Substring match (finds "networking" in "subnetworking")
- `True`: Word boundary match (exact word only)

## Skills Output Format

All skills return structured JSON with:
- **Executive summary**: High-level findings
- **Detailed analysis**: Evidence-based insights
- **Examples**: Specific quotes with dates
- **Recommendations**: Prioritized action items
- **Metrics**: Quantitative data

Skills can be chained:
1. search-messages → sentiment-analysis
2. search-messages → competitive-intel → gtm-insights
3. All skills → comprehensive report

## Tips for Best Results

### Search Strategy

1. **Start broad**: Use general terms first
2. **Refine**: Add specific terms based on initial findings
3. **Include competitors**: Understand relative positioning
4. **Time-based**: Analyze trends over time

### Agent Interaction

1. **Be specific**: "Analyze Tailscale sentiment in self-hosting discussions"
2. **Chain skills**: "Use sentiment-analysis then gtm-insights"
3. **Request examples**: "Include specific quotes and dates"
4. **Ask for priorities**: "What are top 3 actions?"

### Data Quality

1. **Filter empty messages**: Already done in search_networking.py
2. **Context window**: 10 before, 20 after works well
3. **Date ranges**: Compare different time periods
4. **Volume**: 500+ occurrences give good signals

## Output Files

### Search Results
- `networking_search_results/occurrence_NNNN.json`
- Each file contains one occurrence with context

### Analysis Reports
- `analysis_report.json` (from message_analyzer_lib.py)
- Custom reports from agent skills

### Structure
```json
{
  "match_index": 123,
  "matched_terms": ["tailscale"],
  "match_message": {
    "text": "...",
    "date": "...",
    "from": "..."
  },
  "context_messages": [
    // 10+ messages with text content
  ]
}
```

## Troubleshooting

### No results found
- Check search terms spelling
- Verify HTML files are in directory
- Try broader search terms

### Empty context messages
- Increase context window in search script
- Many messages are images/stickers (filtered correctly)

### Agent not finding skills
- Ensure skills are in `.claude/skills/` directory
- Skills must be `.md` files
- Check file permissions

### Python library errors
- Install required packages: `pip install pathlib`
- Use Python 3.7+
- Check file paths are absolute

## Advanced Usage

### Custom Skill Creation

Create new skills in `.claude/skills/`:

```markdown
# My Custom Skill

Description of what this skill does.

## Inputs Required
- input1: Description
- input2: Description

## Process
1. Step 1
2. Step 2

## Output Format
```json
{
  "result": "..."
}
```

## Return to Agent
- What to return
- Format expectations
```

### Extending the Library

Add custom analysis methods to `message_analyzer_lib.py`:

```python
class MessageAnalyzer:
    # ... existing methods ...

    def my_custom_analysis(self) -> Dict:
        """Your custom analysis logic."""
        results = []
        # Your code here
        return {'custom_results': results}
```

### Integration with Other Tools

Export to other formats:

```python
# Export to CSV
import csv
pain_points = analyzer.extract_pain_points()
with open('pain_points.csv', 'w') as f:
    writer = csv.DictWriter(f, fieldnames=pain_points[0].keys())
    writer.writeheader()
    writer.writerows(pain_points)
```

## Contributing

To add new skills:

1. Create `.md` file in `.claude/skills/`
2. Follow the template format
3. Define clear inputs, process, and outputs
4. Include example output JSON
5. Update this README

To enhance the library:

1. Add methods to `MessageAnalyzer` class
2. Include docstrings
3. Add usage examples to README
4. Test with sample data

## License

This agent system is provided as-is for analyzing chat exports.
Ensure you have rights to analyze the message data.

## Support

For issues or questions:
1. Check search results are being generated correctly
2. Verify agent can access skill files
3. Review example workflows above
4. Check Python library has correct paths
