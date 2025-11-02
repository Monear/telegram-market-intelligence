# Sentiment Analysis Skill

Analyze sentiment, emotional tone, and user attitudes in conversations around specific products, features, or topics.

## Inputs Required

- **target_product**: Product/topic to analyze (e.g., "Tailscale")
- **search_results_path**: Path to JSON search results (from search-messages skill)
- **analysis_depth**: "quick" | "standard" | "deep"

## Analysis Dimensions

### 1. Overall Sentiment
- **Positive**: Enthusiasm, satisfaction, recommendations
- **Neutral**: Factual questions, information sharing
- **Negative**: Complaints, frustrations, abandonments
- **Mixed**: Qualified opinions, trade-off discussions

### 2. Sentiment Patterns
- **Excitement indicators**: "!", "love", "amazing", "perfect"
- **Frustration indicators**: "sigh", "unfortunately", "failed", "bah"
- **Uncertainty indicators**: "wonder", "maybe", "not sure", "?"
- **Advocacy indicators**: "recommend", "should", "I use", "works great"

### 3. Context Analysis
- **Use case sentiment**: What contexts are positive vs negative?
- **Feature sentiment**: Which features get praise vs complaints?
- **Competitor sentiment**: How do alternatives compare?
- **Evolution over time**: Is sentiment improving or declining?

## Process

1. **Load conversations**: Read JSON files with matched terms
2. **Extract sentiment signals**: Identify emotional language
3. **Categorize messages**: Classify each relevant message
4. **Identify patterns**: Look for common themes
5. **Track evolution**: Analyze sentiment changes over time

## Output Format

```json
{
  "product": "Tailscale",
  "total_conversations": 22,
  "date_range": "Apr 2023 - Oct 2025",
  "overall_sentiment": {
    "positive": 68,
    "neutral": 23,
    "negative": 9
  },
  "key_themes": {
    "positive": [
      {
        "theme": "Ease of use",
        "count": 8,
        "examples": [
          "I don't have to mess with much to get going (27.02.2025)",
          "easier option (20.04.2024)"
        ]
      },
      {
        "theme": "Platform coverage",
        "count": 5,
        "examples": [
          "clients are available for pretty much everything (27.02.2025)"
        ]
      }
    ],
    "negative": [
      {
        "theme": "Mobile disconnection",
        "count": 2,
        "examples": [
          "Tailscale disconnects on iOS roughly 15mins after screen goes dark (30.05.2024)"
        ]
      },
      {
        "theme": "Vendor lock-in concerns",
        "count": 1,
        "examples": [
          "If their servers fall off the net, does my network die? (02.10.2024)"
        ]
      }
    ]
  },
  "user_journey_sentiment": {
    "awareness": "Positive - mentioned as easier alternative",
    "evaluation": "Mixed - comparing with WireGuard, ZeroTier",
    "adoption": "Positive - quick setup praised",
    "usage": "Mixed - mobile issues, feature gaps"
  },
  "competitive_sentiment": {
    "vs_wireguard": "Positive for ease, negative for control",
    "vs_zerotier": "Positive for open source",
    "vs_native_vpn": "Overwhelmingly positive"
  },
  "advocacy_score": 7.5,
  "detractor_risk": "Low - complainers still using product"
}
```

## Signal Detection

### Positive Signals
- Unsolicited recommendations: "I recommend...", "You should..."
- Success stories: "I got it working", "This works great"
- Comparisons favoring product: "better than...", "easier than..."
- Feature praise: Specific feature mentions with positive context

### Negative Signals
- Frustration expressions: "sigh", "bah", "annoying", "unfortunately"
- Abandonment: "didn't work", "gave up", "going to try X instead"
- Workarounds: "had to...", "workaround is...", "ended up..."
- Unanswered questions: Questions with no resolution in thread

### Neutral Signals
- Technical questions: "How do I...", "Does anyone know..."
- Information sharing: Links, documentation references
- Factual comparisons: Feature tables, technical specs

## Return to Agent

- Sentiment summary with percentages
- Top positive and negative themes with examples
- User journey sentiment breakdown
- Competitive positioning insights
- Advocacy vs detractor analysis
- Recommendations for addressing negative sentiment
