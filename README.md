# Telegram Market Intelligence

> AI-powered GTM intelligence system that extracts competitive insights, market positioning, and customer research from community conversations.

Transforms Telegram chat exports into actionable GTM strategy using Claude Code's multi-agent framework. Built specifically to demonstrate AI-powered market research automation for the [Tailscale AI GTM Engineer position](https://job-boards.greenhouse.io/tailscale/jobs/4607870005).

## Why This Matters

**The Problem:** Understanding what users really think about your product requires sifting through thousands of messages across community channels. Manual analysis doesn't scale and misses subtle signals.

**The Solution:** This automated system:
- **Analyzes 2,000+ messages** in minutes vs days of manual work
- **Extracts competitive intelligence** automatically (WireGuard vs Tailscale vs ZeroTier)
- **Identifies GTM opportunities** from real user language
- **Generates ICP segments** based on actual pain points and use cases
- **Provides evidence-based recommendations** with quotes and timestamps

**Real-World Results** (see `/examples/tailscale`):
- Analyzed 22 Tailscale mentions across 2,219 networking discussions
- Identified 3 distinct ICP segments with specific pain points
- Generated positioning recommendations and content themes
- Extracted competitive positioning opportunities

## Tech Stack

**AI & Agents:**
- Claude Code multi-agent system (5 specialized skills)
- Agent orchestration via Task tool
- Natural language prompt engineering

**Analysis:**
- Python 3 for data processing
- BeautifulSoup4 for HTML parsing
- JSON for structured output
- Regex for pattern matching

**Skills:**
- `search-messages` - Find terms/topics with context
- `sentiment-analysis` - Analyze emotional tone and themes
- `competitive-intel` - Extract competitive comparisons
- `gtm-insights` - Generate GTM strategy from discussions
- `conversation-patterns` - Identify pain points and feature requests

## Key Features

### 🔍 Multi-Agent Analysis System
- **5 specialized AI agents** that work together to extract insights
- **Sequential workflow** - each agent builds on previous outputs
- **Evidence-based** - every insight includes quotes, dates, and context
- **Flexible** - use individual skills or full workflow

### 📊 GTM Intelligence Extraction
- **ICP identification** from actual user language
- **Competitive positioning** based on discussion patterns
- **Pain point analysis** with severity scoring
- **Feature request extraction** (explicit and implicit)
- **Sentiment tracking** over time

### 🎯 Production-Ready Output
- **Structured JSON** for programmatic analysis
- **Markdown reports** for human review
- **30/60/90 day plans** generated from data
- **Messaging recommendations** using user language

## Quick Start

### 1. Prepare Your Data

Export Telegram chat as HTML:
```
Telegram → Chat → ⋮ Menu → Export Chat History → HTML Format
```

Place exported files in `data/downloaded_messages/`.

### 2. Run Search Analysis

```bash
# Search for specific terms (networking, vpn, tailscale, etc.)
python3 src/search_networking.py

# Results saved to: data/networking_search_results/
```

### 3. Analyze with AI Agents

In Claude Code:
```
@message-analyzer analyze sentiment and competitive positioning from the search results
```

The agent will automatically:
1. Load search results
2. Run sentiment analysis
3. Extract competitive intelligence
4. Generate GTM recommendations
5. Provide actionable insights

### 4. Generate Full GTM Strategy

```
@message-analyzer use all skills to create a complete GTM strategy
```

Output includes:
- ICP segments with personas
- Positioning framework
- Messaging recommendations
- Channel strategy
- Content roadmap
- 30/60/90 day execution plan

## Example: Tailscale GTM Intelligence

See `/examples/tailscale/` for a complete real-world example:

**Data:** 2,219 networking discussions (2021-2024)
**Findings:** 22 Tailscale mentions + competitive landscape
**Insights Extracted:**
- 3 ICP segments (time-poor self-hosters, WireGuard refugees, privacy tinkerers)
- Exit node selection as key desktop feature driver
- Positioning opportunities vs WireGuard complexity
- Content themes and channel recommendations

**GTM Opportunities Identified:**
- "Zero-configuration" positioning vs WireGuard
- Desktop client feature marketing (exit nodes, GUI)
- Community channel strategy (r/selfhosted, Linux podcasts)
- Integration guides for desktop environments

[View full analysis →](examples/tailscale/README.md)

## Project Structure

```
.
├── README.md                          ← This file
├── LICENSE                            ← MIT License
├── .gitignore
│
├── src/                               ← Python source code
│   ├── search_networking.py           ← Search script (15+ networking terms)
│   ├── search_tailscale.py            ← Tailscale-specific search
│   ├── message_analyzer_lib.py        ← Python analysis library
│   └── example_analysis.py            ← Usage examples & demos
│
├── docs/                              ← Documentation
│   ├── quick-start.md                 ← Quick start guide
│   └── agent-system.md                ← Agent system documentation
│
├── .claude/                           ← Claude Code agent configuration
│   ├── agents/
│   │   └── message-analyzer.md        ← Main orchestrator agent
│   └── skills/
│       ├── search-messages.md         ← Search & extract skill
│       ├── sentiment-analysis.md      ← Sentiment analysis skill
│       ├── competitive-intel.md       ← Competitive intelligence skill
│       ├── gtm-insights.md            ← GTM strategy skill
│       └── conversation-patterns.md   ← Pattern detection skill
│
├── examples/                          ← Example analyses
│   └── tailscale/                     ← Real Tailscale GTM analysis
│       ├── README.md                  ← Full analysis writeup
│       └── occurrence_*.json          ← Curated message examples
│
└── data/                              ← Data directory (gitignored)
    ├── downloaded_messages/           ← Place Telegram exports here
    ├── networking_search_results/     ← Search results output
    ├── tailscale_search_results/      ← Tailscale-specific results
    └── analysis_report.json           ← Generated analysis reports
```

## Technical Highlights

### Multi-Agent Architecture
- **Agent coordination** via Claude Code's Task tool
- **Skill composition** - agents invoke specialized skills
- **File-based communication** - agents pass context via structured markdown/JSON
- **Stateless execution** - each skill is independently testable

### Why Agents Over Scripts?
- **Adaptable** - agents handle different content types without code changes
- **Context-aware** - AI understands nuance that regex misses
- **Flexible output** - generate reports in any format (markdown, JSON, slides)
- **Self-improving** - agent prompts can be refined without rewriting logic

### Analysis Capabilities
- **Sentiment classification** (positive/negative/neutral/questions)
- **Pain point extraction** with keywords (problem, issue, frustration)
- **Feature requests** (wish, need, looking for, would be nice)
- **Success stories** (works great, love, excellent, solved)
- **Term frequency analysis** across time
- **Contextual message retrieval** (10 before, 20 after each match)

## Use Cases

### Product Marketing
- Extract positioning from competitor comparisons
- Identify messaging themes from user language
- Find social proof quotes and success stories
- Track sentiment changes over time

### Competitive Intelligence
- Monitor brand mentions across communities
- Analyze competitor feature comparisons
- Identify switching moments and reasons
- Track competitive landscape evolution

### Market Research
- Discover ICP segments from actual behavior
- Identify unmet needs and workarounds
- Validate product-market fit signals
- Generate hypothesis for A/B tests

### Content Marketing
- Find content ideas from user questions
- Extract user language for ad copy
- Identify pain points for educational content
- Discover channel preferences (podcasts, YouTube, blogs)

## Agent Usage Examples

**Simple query:**
```
@message-analyzer what are the top 3 pain points in the networking discussions?
```

**Multi-skill workflow:**
```
@message-analyzer:
1. Search for Tailscale and competitors
2. Analyze sentiment
3. Extract competitive positioning
4. Generate GTM recommendations
```

**Specific skill:**
```
@message-analyzer use gtm-insights skill with focus on messaging and positioning
```

**With parameters:**
```
@message-analyzer analyze sentiment for Tailscale discussions from 2024 only
```

## Python Library Usage

For programmatic analysis without agents:

```python
from message_analyzer_lib import MessageAnalyzer

analyzer = MessageAnalyzer('networking_search_results/')

# Get summary stats
stats = analyzer.get_summary_stats()
# → 504 occurrences, date range, term frequency

# Extract insights
pain_points = analyzer.extract_pain_points()
feature_requests = analyzer.extract_feature_requests()
success_stories = analyzer.extract_success_stories()
sentiment = analyzer._analyze_sentiment()

# Generate full report
report = analyzer.generate_report('output.json')
```

## Why This Approach?

**Traditional market research:**
- Surveys (biased by what you ask)
- Focus groups (expensive, slow)
- Social listening tools (surface-level metrics)

**This system:**
- ✅ Analyzes what users actually say (not what they think you want to hear)
- ✅ Extracts evidence with quotes and timestamps
- ✅ Identifies patterns humans miss (subtle signals, temporal trends)
- ✅ Generates actionable GTM strategy (not just data dumps)
- ✅ Scales to multiple sources (Reddit, Discord, HackerNews, etc.)

## Extending the System

### Add New Search Terms
Edit `search_networking.py`:
```python
SEARCH_TERMS = [
    ('your-product', False),
    ('competitor-name', True),  # True = exact word match
]
```

### Create Custom Skills
Add `.claude/skills/your-skill.md`:
```markdown
# Your Skill Name

## Purpose
What this skill does

## Inputs Required
- parameter1: Description

## Process
1. Step 1
2. Step 2

## Output Format
Structured output example
```

### Extend Python Library
Add methods to `message_analyzer_lib.py`:
```python
def your_custom_analysis(self) -> Dict:
    """Your analysis logic."""
    return results
```

## Relevance to Tailscale AI GTM Engineer Role

This project directly addresses key requirements from the [job posting](https://job-boards.greenhouse.io/tailscale/jobs/4607870005):

### Job Requirement → Project Demonstration

**"Prototype and launch AI-powered workflows to improve speed, personalization, and targeting"**
→ ✅ Built 5-agent system that transforms 2,000+ messages into GTM strategy in minutes (vs days of manual research)

**"Partner with leads to prioritize and run high-impact growth experiments"**
→ ✅ System generates testable hypotheses: ICP segments, messaging variations, channel priorities based on real user data

**"Automate repetitive GTM processes"**
→ ✅ Automated market research workflow: message collection → search → sentiment analysis → competitive intel → GTM recommendations

**"Use APIs, webhooks, and LLMs to connect systems"**
→ ✅ Integrated Python data processing, Claude Code agents (LLMs), and structured JSON output for downstream systems

**"Drive innovation in marketing technology"**
→ ✅ Novel approach: community conversations as primary research source vs traditional surveys/focus groups

### Technical Skills Match

- ✅ **Multi-agent orchestration** - 5 specialized skills working together
- ✅ **LLM integration** - Claude Code agents with sophisticated prompt engineering
- ✅ **Data-driven insights** - Evidence-based recommendations with quotes and timestamps
- ✅ **Cross-functional thinking** - Bridges engineering (Python, agents, data) and marketing (GTM strategy, positioning)
- ✅ **Rapid prototyping** - Agent-based system adaptable to any community data source

### Real-World Proof: Tailscale Analysis

**Already analyzed Tailscale's competitive landscape** (see `/examples/tailscale/`):
- 2,219 networking discussions from Linux community Telegram (2021-2024)
- 22 Tailscale mentions with competitive context (WireGuard, ZeroTier)
- Generated 3 ICP segments with specific pain points
- Identified positioning opportunities and content themes
- Created actionable 30/60/90 day GTM plan

**Key findings:**
- Tailscale has 40% the mindshare of WireGuard but nearly equal to ZeroTier
- Exit node selection is key driver for desktop adoption
- "Zero-configuration" positioning opportunity vs WireGuard complexity
- Community channel strategy recommendations (r/selfhosted, Linux podcasts)

This demonstrates **immediate applicability to Tailscale's GTM operations** - the system already understands your market, competitors, and customer segments.

## Documentation

- [docs/quick-start.md](docs/quick-start.md) - Complete usage guide
- [docs/agent-system.md](docs/agent-system.md) - Agent system documentation
- [examples/tailscale/README.md](examples/tailscale/README.md) - Real GTM analysis example

## Requirements

- Python 3.7+
- Claude Code (for agent execution)
- BeautifulSoup4 (for HTML parsing)
- No external API keys required for basic functionality

## Installation

```bash
git clone https://github.com/yourusername/telegram-market-intelligence.git
cd telegram-market-intelligence

# Create data directory for your exports
mkdir -p data/downloaded_messages

# Place your Telegram HTML exports in data/downloaded_messages/

# Run search
python3 src/search_networking.py

# Analyze with agents (in Claude Code)
@message-analyzer analyze the search results
```

## License

MIT License - see LICENSE for details

## Contributing

Contributions welcome! This project demonstrates:
- Modern AI agent architecture
- GTM intelligence automation
- Community-driven market research
- Practical LLM applications

## Acknowledgments

- Built for analyzing community discussions for GTM intelligence
- Demonstrates Claude Code's multi-agent capabilities
- Example analysis based on real Tailscale community data
- Showcases AI-powered market research automation

---

**Note:** This tool works with any HTML chat export (Telegram, Slack exports, Discord, etc.). The Tailscale example demonstrates capabilities - apply to your own community data for similar insights.
