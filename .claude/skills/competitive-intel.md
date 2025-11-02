# Competitive Intelligence Skill

Extract competitive insights by analyzing how products are discussed, compared, and positioned in conversations.

## Inputs Required

- **target_product**: Primary product to analyze (e.g., "Tailscale")
- **competitors**: List of competitors to track (e.g., ["WireGuard", "ZeroTier"])
- **search_results_path**: Path to search results directory
- **focus_areas**: ["positioning", "features", "pricing", "usability"] (optional)

## Analysis Framework

### 1. Competitive Mentions
- **Co-occurrence**: When competitors are mentioned together
- **Comparison context**: "vs", "better than", "instead of", "alternative to"
- **Migration patterns**: "switching from", "moved to", "tried X but"
- **Recommendation context**: When users recommend one over another

### 2. Feature Comparison Matrix
Extract what features/attributes are compared:
- Performance
- Ease of setup
- Platform support
- Open source status
- Configuration complexity
- Mobile support
- Self-hosting options

### 3. Decision Criteria
Understand what drives product choice:
- **Technical criteria**: Performance, security, architecture
- **Practical criteria**: Setup time, platform support, documentation
- **Strategic criteria**: Open source, vendor lock-in, long-term viability
- **Emotional criteria**: Trust, community, brand perception

### 4. Win/Loss Analysis
- **Wins**: Why users choose target product over competitors
- **Losses**: Why users choose competitors over target product
- **Defection**: Users switching away from target product
- **Acquisition**: Users switching to target product

## Process

1. **Load all search results**: Include target product + competitor terms
2. **Identify comparison discussions**: Find messages comparing products
3. **Extract decision factors**: What influences choice?
4. **Map user language**: How do users describe differences?
5. **Track sentiment by competitor**: Positive/negative for each
6. **Identify positioning gaps**: What's not being said?

## Output Format

```json
{
  "target_product": "Tailscale",
  "competitors_analyzed": ["WireGuard", "ZeroTier", "OpenVPN"],
  "analysis_period": "Apr 2023 - Oct 2025",
  "total_comparative_discussions": 15,

  "competitive_mentions": {
    "wireguard": {
      "total_mentions": 53,
      "co_mentioned_with_target": 8,
      "sentiment": "Positive but complex",
      "positioning": "Technical foundation / Complex configuration"
    },
    "zerotier": {
      "total_mentions": 25,
      "co_mentioned_with_target": 3,
      "sentiment": "Neutral to positive",
      "positioning": "Alternative with different trade-offs"
    }
  },

  "comparison_themes": [
    {
      "theme": "Ease of use",
      "target_position": "Winner",
      "evidence": [
        "Tailscale for an easier option (20.04.2024)",
        "I don't have to mess with much (27.02.2025)"
      ],
      "competitor_position": "WireGuard requires config files"
    },
    {
      "theme": "Open source",
      "target_position": "Unknown advantage",
      "evidence": [
        "TS is OS while ZT is not. I thought both were closed (14.04.2024)"
      ],
      "insight": "Users don't know Tailscale is open source"
    },
    {
      "theme": "Control vs convenience",
      "target_position": "Mixed",
      "evidence": [
        "couple long-term downsides compared to kernel wg (20.04.2024)"
      ],
      "competitor_position": "WireGuard offers more control"
    }
  ],

  "decision_criteria": {
    "top_factors": [
      {
        "factor": "Setup time/complexity",
        "importance": "Critical",
        "target_performance": "Strong advantage",
        "quotes": ["doesn't have to mess with much", "easier option"]
      },
      {
        "factor": "Platform coverage",
        "importance": "High",
        "target_performance": "Strong advantage",
        "quotes": ["available for pretty much everything - including TrueNAS"]
      },
      {
        "factor": "Configuration control",
        "importance": "Medium",
        "target_performance": "Perceived weakness",
        "quotes": ["long-term downsides compared to kernel wg"]
      }
    ]
  },

  "win_loss_analysis": {
    "wins": [
      {
        "reason": "Ease of setup",
        "frequency": "High",
        "user_type": "Self-hosters, time-constrained users",
        "evidence": "Multiple mentions of 'easier', 'just works'"
      },
      {
        "reason": "Platform support",
        "frequency": "Medium",
        "user_type": "Multi-device users",
        "evidence": "TrueNAS, mobile, desktop support"
      }
    ],
    "losses": [
      {
        "reason": "Need for configuration control",
        "frequency": "Low",
        "user_type": "Power users, specific networking needs",
        "evidence": "WireGuard preferred for 'kernel configuration'"
      }
    ],
    "unknown_features": [
      {
        "feature": "Open source status",
        "impact": "High",
        "evidence": "User surprised to learn Tailscale is open source",
        "opportunity": "Amplify this in messaging"
      }
    ]
  },

  "positioning_opportunities": [
    {
      "opportunity": "Clarify open source story",
      "priority": "High",
      "rationale": "Users assume Tailscale is closed source",
      "action": "Content campaign + Headscale partnership messaging"
    },
    {
      "opportunity": "Acknowledge WireGuard trade-off",
      "priority": "Medium",
      "rationale": "Users respect honesty about configuration vs convenience",
      "action": "Create 'When to use Tailscale vs raw WireGuard' content"
    },
    {
      "opportunity": "Emphasize mobile/desktop support",
      "priority": "Medium",
      "rationale": "Platform coverage is valued but underemphasized",
      "action": "Platform matrix on homepage, case studies"
    }
  ],

  "user_language_mapping": {
    "dont_say": ["Zero-config mesh VPN", "WireGuard-based"],
    "do_say": ["Networking that just works", "Works everywhere", "No config files"],
    "evidence": "Users describe it as 'easier', 'don't have to mess with much', 'available for everything'"
  },

  "competitive_threats": [
    {
      "competitor": "WireGuard",
      "threat_level": "Low",
      "rationale": "Different target user - power users who want control",
      "defensive_strategy": "Position as complementary, not competitive"
    },
    {
      "competitor": "ZeroTier",
      "threat_level": "Medium",
      "rationale": "Direct alternative in same use cases",
      "defensive_strategy": "Emphasize open source status, community size"
    }
  ]
}
```

## Special Analysis Types

### Migration Pattern Analysis
Track users moving between products:
```
"switching from X to Y" → Why did they switch?
"tried X but Y" → What was the breaking point?
"went back to X" → What made them leave Y?
```

### Perception Gap Analysis
What users believe vs reality:
- "Thought both were closed source" → Reality: Tailscale is open
- "Vendor lock-in concern" → Reality: Headscale exists
- Identify other misconceptions

### Feature Parity Analysis
What features are compared and how:
- Present in both: How do implementations compare?
- Present in competitor: What's the workaround or roadmap?
- Present in target: Is it being promoted enough?

## Return to Agent

- Competitive positioning summary
- Win/loss themes with evidence
- Decision criteria ranked by importance
- Positioning opportunities with priority
- User language recommendations
- Specific threats and defensive strategies
- Content gaps to address competitive questions
