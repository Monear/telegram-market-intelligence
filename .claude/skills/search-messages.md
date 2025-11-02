# Search Messages Skill

Search for specific terms or topics across HTML message exports and extract relevant conversations with context.

## Inputs Required

- **search_terms**: List of terms to search for (comma-separated)
- **context_before**: Number of messages before match (default: 10)
- **context_after**: Number of messages after match (default: 20)
- **filter_empty**: Whether to filter empty messages (default: true)
- **output_directory**: Where to save results (default: search_results)

## Process

1. **Validate inputs**: Ensure search terms are provided
2. **Use search_networking.py**: Modify or run the existing script
3. **Parse results**: Read generated JSON files
4. **Filter and rank**: Sort by relevance, date, or conversation density
5. **Return summary**: Count of occurrences, date range, top conversations

## Execution

```python
# Use the existing search_networking.py script
# Modify SEARCH_TERMS list with user's terms
# Run: python3 search_networking.py
# Parse output JSON files from results directory
```

## Output Format

```json
{
  "search_terms": ["tailscale", "wireguard"],
  "total_messages_scanned": 603884,
  "total_occurrences": 504,
  "date_range": {
    "first": "18.04.2023",
    "last": "23.10.2025"
  },
  "term_breakdown": {
    "tailscale": 22,
    "wireguard": 53
  },
  "top_conversations": [
    {
      "file": "occurrence_0013.json",
      "date": "23.11.2024",
      "matched_terms": ["tailscale"],
      "preview": "Publicly signed SSL certificates with Tailscale...",
      "context_messages": 12
    }
  ]
}
```

## Return to Agent

- Summary of search results
- Path to detailed JSON files
- Highlighted interesting conversations
- Recommendations for which occurrences to deep-dive
