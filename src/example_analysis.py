#!/usr/bin/env python3
"""
Example: How to use the Message Analyzer Library

This script demonstrates common analysis patterns for chat exports.

Run from project root:
    python3 src/example_analysis.py
"""

import sys
from pathlib import Path

# Add src directory to Python path
sys.path.insert(0, str(Path(__file__).parent))

from message_analyzer_lib import MessageAnalyzer
import json


def analyze_product_mentions(results_dir: str, product_name: str):
    """Example: Analyze mentions of a specific product."""
    print(f"\n{'='*60}")
    print(f"Analyzing {product_name} mentions...")
    print(f"{'='*60}\n")

    analyzer = MessageAnalyzer(results_dir)

    # Get overall stats
    stats = analyzer.get_summary_stats()
    print(f"📊 Total occurrences: {stats['total_occurrences']}")
    print(f"📅 Date range: {stats['date_range']['first']} to {stats['date_range']['last']}")

    # Term frequency
    print(f"\n🔢 Term frequency:")
    for term, count in sorted(stats['term_frequency'].items(), key=lambda x: x[1], reverse=True)[:10]:
        print(f"   {term}: {count}")

    # Sentiment analysis
    print(f"\n😊 Sentiment Analysis:")
    sentiment = analyzer._analyze_sentiment()
    print(f"   Positive: {sentiment['positive_percent']}%")
    print(f"   Negative: {sentiment['negative_percent']}%")
    print(f"   Questions: {sentiment['questions_count']}")

    # Pain points
    print(f"\n❌ Top Pain Points:")
    pain_points = analyzer.extract_pain_points()
    for i, pain in enumerate(pain_points[:5], 1):
        print(f"   {i}. [{pain['keyword']}] {pain['text'][:80]}...")
        print(f"      Date: {pain['date']}")

    # Success stories
    print(f"\n✅ Success Stories:")
    success = analyzer.extract_success_stories()
    for i, story in enumerate(success[:5], 1):
        print(f"   {i}. {story['text'][:80]}...")
        print(f"      Date: {story['date']}")

    # Feature requests
    print(f"\n💡 Feature Requests:")
    requests = analyzer.extract_feature_requests()
    for i, req in enumerate(requests[:5], 1):
        print(f"   {i}. {req['text'][:80]}...")
        print(f"      Date: {req['date']}")


def compare_competitors(results_dir: str, competitors: list):
    """Example: Compare mentions of competing products."""
    print(f"\n{'='*60}")
    print(f"Competitive Comparison...")
    print(f"{'='*60}\n")

    analyzer = MessageAnalyzer(results_dir)

    # Find comparison discussions
    comparisons = analyzer.identify_comparisons(competitors)

    print(f"📊 Found {len(comparisons)} comparative discussions\n")

    if comparisons:
        print("🥊 Competitive Mentions:")
        for comp in comparisons[:5]:
            print(f"\n   Date: {comp['date']}")
            print(f"   Competitors: {', '.join(comp['competitors_mentioned'])}")
            print(f"   Text: {comp['text'][:100]}...")


def analyze_temporal_trends(results_dir: str, product_name: str):
    """Example: Analyze how discussions evolve over time."""
    print(f"\n{'='*60}")
    print(f"Temporal Trends for {product_name}...")
    print(f"{'='*60}\n")

    analyzer = MessageAnalyzer(results_dir)

    # Filter by product
    product_occurrences = analyzer.filter_by_term(product_name)

    if not product_occurrences:
        print(f"No occurrences found for {product_name}")
        return

    # Group by year
    by_year = {}
    for occ in product_occurrences:
        match_msg = occ.get('match_message', {})
        date_title = match_msg.get('date_title', '')

        if date_title:
            year = date_title.split('.')[-1][:4]
            if year not in by_year:
                by_year[year] = []
            by_year[year].append(occ)

    print("📈 Mentions by year:")
    for year in sorted(by_year.keys()):
        count = len(by_year[year])
        bar = '█' * (count // 2)
        print(f"   {year}: {bar} ({count})")


def generate_gtm_insights(results_dir: str, product_name: str):
    """Example: Generate GTM insights summary."""
    print(f"\n{'='*60}")
    print(f"GTM Insights for {product_name}...")
    print(f"{'='*60}\n")

    analyzer = MessageAnalyzer(results_dir)

    # Get product-specific occurrences
    product_occurrences = analyzer.filter_by_term(product_name)

    if not product_occurrences:
        print(f"No occurrences found for {product_name}")
        return

    print(f"📊 Analyzing {len(product_occurrences)} {product_name} mentions\n")

    # Key themes
    print("🎯 Key Themes:")

    # Positive themes
    positive_keywords = ['easy', 'simple', 'works', 'great', 'love', 'recommend']
    negative_keywords = ['unfortunately', 'issue', 'problem', 'doesn\'t', 'failed']

    positive_count = 0
    negative_count = 0

    for occ in product_occurrences:
        text = occ.get('match_message', {}).get('text', '').lower()

        if any(kw in text for kw in positive_keywords):
            positive_count += 1
        if any(kw in text for kw in negative_keywords):
            negative_count += 1

    total = len(product_occurrences)
    print(f"   Positive mentions: {positive_count}/{total} ({round(positive_count/total*100, 1)}%)")
    print(f"   Negative mentions: {negative_count}/{total} ({round(negative_count/total*100, 1)}%)")

    print(f"\n📝 Recommended Actions:")
    print(f"   1. Deep-dive into positive themes for messaging")
    print(f"   2. Address negative themes in product/docs")
    print(f"   3. Amplify success stories in marketing")
    print(f"   4. Create content addressing unanswered questions")


def main():
    """Run example analyses."""

    # Configuration
    RESULTS_DIR = "data/networking_search_results"
    PRODUCT = "tailscale"
    COMPETITORS = ["wireguard", "zerotier", "openvpn"]

    print("\n" + "="*60)
    print("MESSAGE ANALYZER - EXAMPLE ANALYSES")
    print("="*60)

    # Run different analyses
    try:
        # 1. Comprehensive product analysis
        analyze_product_mentions(RESULTS_DIR, PRODUCT)

        # 2. Competitive comparison
        compare_competitors(RESULTS_DIR, COMPETITORS)

        # 3. Temporal trends
        analyze_temporal_trends(RESULTS_DIR, PRODUCT)

        # 4. GTM insights
        generate_gtm_insights(RESULTS_DIR, PRODUCT)

        # 5. Generate full report
        print(f"\n{'='*60}")
        print("Generating full report...")
        print(f"{'='*60}\n")

        analyzer = MessageAnalyzer(RESULTS_DIR)
        report = analyzer.generate_report('data/analysis_report.json')

        print(f"✅ Full report saved to: data/analysis_report.json")
        print(f"\nReport includes:")
        print(f"   - {report['summary']['total_occurrences']} total occurrences")
        print(f"   - {len(report['pain_points'])} pain points")
        print(f"   - {len(report['feature_requests'])} feature requests")
        print(f"   - {len(report['success_stories'])} success stories")

    except Exception as e:
        print(f"\n❌ Error: {e}")
        print(f"\nMake sure you have search results in: {RESULTS_DIR}/")
        print(f"Run: python3 src/search_networking.py")


if __name__ == "__main__":
    main()
