# Go-To-Market Insights Skill

Generate actionable GTM strategy recommendations based on conversation analysis, including positioning, messaging, ICP, and channel strategy.

## Inputs Required

- **product_name**: Product being analyzed
- **search_results_path**: Path to search results
- **sentiment_analysis**: Results from sentiment-analysis skill (optional)
- **competitive_intel**: Results from competitive-intel skill (optional)
- **gtm_focus**: ["positioning", "messaging", "icp", "channels", "content"] (optional)

## Analysis Framework

### 1. User Segmentation & ICP
From conversations, identify:
- **Who is talking**: Role indicators, technical level, use cases
- **Pain points**: What problems are they trying to solve?
- **Jobs to be done**: What outcome are they seeking?
- **Buying signals**: Intent indicators, evaluation criteria
- **Persona clusters**: Group similar users

### 2. Positioning Analysis
Extract positioning from how users talk:
- **Category**: What category do users place the product in?
- **Differentiation**: What makes it different in user language?
- **Value props**: What benefits do users highlight?
- **Alternatives**: What are they comparing it to?
- **Use cases**: When/why do they reach for this product?

### 3. Messaging Insights
Mine user language for messaging:
- **Hero messages**: How do users describe it in one sentence?
- **Feature benefits**: How do they describe what it does?
- **Proof points**: What evidence of value do they cite?
- **Objection handling**: What concerns come up and how are they resolved?
- **Call to action**: What prompts them to try or adopt?

### 4. Channel Strategy
Identify where and how to reach users:
- **Community channels**: Where are these discussions happening?
- **Influencers**: Who do they listen to?
- **Content preferences**: What formats resonate? (tutorials, comparisons, etc.)
- **Discovery paths**: How did they first hear about it?
- **Sharing behavior**: When do they recommend to others?

### 5. Content Strategy
What content is needed:
- **Content gaps**: Questions without good answers
- **High-intent searches**: What are they trying to learn?
- **Objection content**: Addressing concerns
- **Comparison content**: Competitive positioning
- **Use case content**: Specific implementation guides

## Process

1. **Load all analysis results**: Search, sentiment, competitive intel
2. **Identify user personas**: Cluster by role, technical level, use case
3. **Extract value propositions**: How do users describe value?
4. **Map buyer journey**: Awareness → Consideration → Decision → Advocacy
5. **Identify channels**: Where are these users active?
6. **Generate recommendations**: Prioritized GTM actions

## Output Format

```json
{
  "product": "Tailscale",
  "analysis_summary": {
    "total_conversations": 22,
    "unique_users_estimated": 15,
    "date_range": "Apr 2023 - Oct 2025",
    "community_maturity": "Growing - consistent mentions over time"
  },

  "icp_segments": [
    {
      "segment_name": "Time-Poor Self-Hosters",
      "size_estimate": "Primary (60% of conversations)",
      "characteristics": {
        "role": "Homelab enthusiasts, self-hosters",
        "technical_level": "Intermediate - can set up services but values simplicity",
        "pain_points": [
          "Port forwarding complexity",
          "SSL certificate management",
          "Router configuration",
          "Multi-device access"
        ],
        "jobs_to_be_done": "Securely access home services from anywhere without networking hassle",
        "current_alternatives": "WireGuard (too complex), VPNs (limited), port forwarding (insecure)",
        "buying_signals": ["tired of config files", "need multi-device support", "SSL cert struggles"]
      },
      "evidence": [
        "I don't have to mess with much to get going (27.02.2025)",
        "Publicly signed SSL certificates with Tailscale is quite the combination (23.11.2024)",
        "port tunnel a port on your firewall - not hugely user-friendly (05.01.2025)"
      ],
      "priority": "High",
      "channel_fit": "r/selfhosted, HomeAssistant forums, technical podcasts"
    },
    {
      "segment_name": "WireGuard Refugees",
      "size_estimate": "Secondary (25% of conversations)",
      "characteristics": {
        "role": "Power users, DevOps, technical professionals",
        "technical_level": "Advanced - comfortable with kernel configs",
        "pain_points": [
          "WireGuard config management at scale",
          "Key management complexity",
          "Multi-peer configuration"
        ],
        "jobs_to_be_done": "Keep WireGuard performance without config file management",
        "current_alternatives": "Raw WireGuard, self-managed configs",
        "buying_signals": ["scaling WireGuard", "tired of wg-quick", "need central management"]
      },
      "evidence": [
        "Tailscale for an easier option, though it has couple long-term downsides compared to kernel wg (20.04.2024)",
        "The key was clear notes on the wg0 conf files (20.04.2024)"
      ],
      "priority": "Medium",
      "channel_fit": "r/WireGuard, HackerNews, technical blogs"
    }
  ],

  "positioning_recommendations": {
    "current_perception": "Easy VPN alternative built on WireGuard",
    "recommended_position": "The networking tool that just works—everywhere",
    "rationale": "Users value simplicity and ubiquity over technical specs",

    "positioning_statement": {
      "for": "Self-hosters and technical teams",
      "who_need": "secure remote access without networking complexity",
      "product_is": "a zero-config mesh network",
      "that": "works across all your devices instantly",
      "unlike": "WireGuard configs and traditional VPNs",
      "product_offers": "WireGuard performance without the setup pain"
    },

    "category_positioning": "Don't fight for 'VPN' category - own 'mesh networking made easy'",

    "differentiation_pillars": [
      {
        "pillar": "Works Everywhere",
        "evidence": "clients are available for pretty much everything - including TrueNAS",
        "messaging": "From TrueNAS to iPhone, one install"
      },
      {
        "pillar": "No Port Forwarding",
        "evidence": "port forwarding is 'not hugely user-friendly'",
        "messaging": "Seriously, none. Zero. Zilch."
      },
      {
        "pillar": "Actually Open Source",
        "evidence": "TS is OS while ZT is not. I thought both were closed",
        "messaging": "Open source with Headscale as proof"
      }
    ]
  },

  "messaging_framework": {
    "hero_message": "The VPN that doesn't feel like a VPN",
    "tagline_options": [
      "Networking that just works",
      "WireGuard, minus the config files",
      "Connect your devices. That's it."
    ],

    "value_propositions": [
      {
        "prop": "5-minute setup",
        "user_language": "I don't have to mess with much",
        "benefit": "Get back to building instead of networking",
        "proof_point": "Install → Login → Connected"
      },
      {
        "prop": "Universal platform support",
        "user_language": "available for pretty much everything",
        "benefit": "One solution for all your devices",
        "proof_point": "TrueNAS, Linux, Windows, iOS, Android"
      },
      {
        "prop": "SSL made easy",
        "user_language": "Publicly signed SSL certificates with Tailscale is quite the combination",
        "benefit": "No more self-signed cert dance",
        "proof_point": "Wildcard DNS + Let's Encrypt tutorial"
      }
    ],

    "objection_handling": [
      {
        "objection": "Vendor lock-in / what if Tailscale dies?",
        "frequency": "Medium",
        "current_answer": "Headscale exists (self-hosted control plane)",
        "recommended_response": "Open source with Headscale as your insurance policy",
        "content_needed": "Technical deep-dive on control vs data plane"
      },
      {
        "objection": "Less control than raw WireGuard",
        "frequency": "Low",
        "current_answer": "Trade-off for convenience",
        "recommended_response": "Acknowledge honestly, position as feature not bug",
        "content_needed": "When to use Tailscale vs raw WireGuard guide"
      },
      {
        "objection": "Mobile reliability issues",
        "frequency": "Low but critical",
        "current_answer": "iOS limitations",
        "recommended_response": "Transparent about platform constraints, show workarounds",
        "content_needed": "iOS background connection guide"
      }
    ],

    "cta_recommendations": [
      {
        "stage": "Awareness",
        "cta": "See how it works in 2 minutes (video)",
        "rationale": "Visual proof of simplicity"
      },
      {
        "stage": "Consideration",
        "cta": "Compare Tailscale vs WireGuard vs ZeroTier",
        "rationale": "Address evaluation criteria directly"
      },
      {
        "stage": "Decision",
        "cta": "Install your first device",
        "rationale": "Low friction, immediate value"
      }
    ]
  },

  "channel_strategy": {
    "primary_channels": [
      {
        "channel": "r/selfhosted",
        "audience_size": "Large",
        "engagement_type": "Technical discussions, tutorials",
        "content_strategy": "How-to guides, setup tutorials, SSL guides",
        "presence_required": "Active community member, not sales",
        "kpis": ["Mention sentiment", "Tutorial upvotes", "Questions answered"]
      },
      {
        "channel": "Technical Podcasts",
        "examples": ["Linux Unplugged", "Self-Hosted", "2.5 Admins"],
        "audience_size": "Medium but highly targeted",
        "engagement_type": "Deep-dives, founder interviews",
        "content_strategy": "Technical architecture, open source story, use cases",
        "presence_required": "Quarterly appearances, sponsor consideration"
      },
      {
        "channel": "YouTube",
        "content_types": ["Setup tutorials", "Comparison videos", "Use case demos"],
        "audience_size": "Large",
        "engagement_type": "Tutorial seekers",
        "content_strategy": "Screen recordings, quick wins, troubleshooting",
        "kpis": ["View completion rate", "Tutorial completion", "Comments sentiment"]
      }
    ],

    "secondary_channels": [
      {
        "channel": "HackerNews",
        "strategy": "Thoughtful technical discussions, Show HN posts",
        "frequency": "Opportunistic (when relevant)"
      },
      {
        "channel": "HomeAssistant Community",
        "strategy": "Integration guides, automation examples",
        "frequency": "Monthly"
      }
    ],

    "influencer_strategy": {
      "target_profiles": [
        "Homelab YouTubers (TechnoTim, NetworkChuck style)",
        "Self-hosting bloggers",
        "Linux podcast hosts"
      ],
      "engagement_approach": "Value-first, no hard sells",
      "content_collaboration": "Co-create tutorials, sponsor episodes",
      "tracking": "Referral codes, utm tracking, sentiment monitoring"
    }
  },

  "content_strategy": {
    "content_gaps_priority": [
      {
        "gap": "Tailscale + Reverse Proxy + SSL Guide",
        "priority": "Critical",
        "evidence": [
          "Wildcard DNS pattern mentioned (23.11.2024)",
          "SSL combination praised but not documented"
        ],
        "format": "Video + written tutorial",
        "cta": "Sign up to avoid cert renewal dance",
        "estimated_impact": "High - addresses top use case"
      },
      {
        "gap": "Tailscale vs ZeroTier: Open Source Story",
        "priority": "High",
        "evidence": "User surprised both aren't closed source (14.04.2024)",
        "format": "Comparison page + blog post",
        "cta": "Emphasize Headscale option",
        "estimated_impact": "Medium - corrects misconception"
      },
      {
        "gap": "Desktop Client Comparison",
        "priority": "Medium",
        "evidence": "Users trying multiple clients (KTailctl, Trayscale failures)",
        "format": "KB article",
        "cta": "Official client download",
        "estimated_impact": "Medium - reduces friction"
      }
    ],

    "content_themes": [
      {
        "theme": "Self-Hosting Made Easy",
        "messaging": "Stop fighting with networking, start building",
        "content_types": ["Tutorials", "Case studies", "Integration guides"],
        "frequency": "Weekly"
      },
      {
        "theme": "Open Source + Privacy",
        "messaging": "Open source with Headscale escape hatch",
        "content_types": ["Architecture deep-dives", "Headscale guides", "Security audits"],
        "frequency": "Monthly"
      },
      {
        "theme": "WireGuard, Simplified",
        "messaging": "Keep the performance, lose the config files",
        "content_types": ["Technical comparisons", "Migration guides", "Architecture posts"],
        "frequency": "Quarterly"
      }
    ]
  },

  "gtm_priorities_30_60_90": {
    "days_1_30": {
      "focus": "Community Listening & Quick Wins",
      "actions": [
        "Set up monitoring for r/selfhosted, r/homelab mentions",
        "Interview 10 power users from these conversations",
        "Ship Tailscale + SSL + Reverse Proxy tutorial",
        "Launch 'Self-Hosters' landing page"
      ],
      "metrics": ["Community sentiment", "Tutorial engagement", "Landing page conversions"]
    },
    "days_31_60": {
      "focus": "Content Blitz & Channel Activation",
      "actions": [
        "Publish 3 priority tutorials",
        "Guest post on r/selfhosted",
        "Appear on 2 technical podcasts",
        "Launch Headscale partnership messaging"
      ],
      "metrics": ["Organic mention increase", "Tutorial completion rate", "Podcast download reach"]
    },
    "days_61_90": {
      "focus": "Community Programs & Feedback Loop",
      "actions": [
        "Monthly self-hoster office hours",
        "Case study: 'How 10,000 self-hosters use Tailscale'",
        "Referral program for homelab community",
        "Product feedback loop from community insights"
      ],
      "metrics": ["Community advocacy (NPS)", "Referral signups", "Feature request alignment"]
    }
  },

  "success_metrics": {
    "north_star": "Self-hosted community adoption → SMB team plan upgrades",
    "leading_indicators": [
      "r/selfhosted mention sentiment (target: 80% positive)",
      "Tutorial completion rates (target: >60%)",
      "Community questions answered <24h (target: >80%)",
      "Free → Team upgrade for homelab groups (target: 5% quarterly)"
    ],
    "lagging_indicators": [
      "SMB signups from homelab users (track: user journey)",
      "Developer advocacy → B2B pipeline (track: referral source)",
      "NPS among self-hosting segment (target: >60)"
    ]
  },

  "risk_mitigation": {
    "competitive_threats": [
      {
        "threat": "WireGuard configuration tools improve",
        "mitigation": "Emphasize ecosystem, not just setup simplicity",
        "monitoring": "Track mentions of wg-easy, wiretrustee, etc."
      },
      {
        "threat": "Platform reliability concerns (ToS changes)",
        "mitigation": "Proactive transparency, Headscale messaging",
        "monitoring": "Community sentiment after policy changes"
      }
    ],
    "product_gaps": [
      {
        "gap": "Mobile disconnect issues",
        "impact": "Blocks self-hosting use case",
        "recommendation": "Transparent docs + feature prioritization"
      },
      {
        "gap": "Desktop client UX",
        "impact": "Friction in adoption",
        "recommendation": "Improve official clients, better 3rd-party docs"
      }
    ]
  }
}
```

## Return to Agent

- ICP segments with personas and evidence
- Positioning recommendations with rationale
- Messaging framework with user language
- Channel strategy prioritized by fit
- Content roadmap with priority and impact
- 30/60/90 day GTM plan
- Success metrics and KPIs
- Risk mitigation strategies
