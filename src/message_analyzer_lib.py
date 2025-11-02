#!/usr/bin/env python3
"""
Message Analyzer Library

Helper functions for analyzing HTML message export results.
Used by Claude Code skills to process search results and extract insights.
"""

import json
import os
import re
from pathlib import Path
from typing import List, Dict, Optional, Tuple
from collections import defaultdict, Counter
from datetime import datetime


class MessageAnalyzer:
    """Main analyzer class for processing message search results."""

    def __init__(self, results_directory: str):
        """
        Initialize analyzer with a results directory.

        Args:
            results_directory: Path to directory containing JSON search results
        """
        self.results_dir = Path(results_directory)
        self.occurrences = []
        self.load_results()

    def load_results(self):
        """Load all JSON result files from the directory."""
        json_files = sorted(self.results_dir.glob("occurrence_*.json"))

        for json_file in json_files:
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    occurrence = json.load(f)
                    self.occurrences.append(occurrence)
            except Exception as e:
                print(f"Error loading {json_file}: {e}")

        print(f"Loaded {len(self.occurrences)} occurrences")

    def get_date_range(self) -> Tuple[Optional[str], Optional[str]]:
        """Get the date range of conversations."""
        dates = []

        for occ in self.occurrences:
            match_msg = occ.get('match_message', {})
            date_title = match_msg.get('date_title', '')
            if date_title:
                dates.append(date_title)

        if not dates:
            return None, None

        dates_sorted = sorted(dates)
        return dates_sorted[0], dates_sorted[-1]

    def get_term_frequency(self) -> Dict[str, int]:
        """Get frequency of matched terms."""
        term_counts = Counter()

        for occ in self.occurrences:
            matched_terms = occ.get('matched_terms', [])
            for term in matched_terms:
                term_counts[term] += 1

        return dict(term_counts)

    def filter_by_term(self, term: str) -> List[Dict]:
        """Filter occurrences by specific term."""
        return [
            occ for occ in self.occurrences
            if term.lower() in [t.lower() for t in occ.get('matched_terms', [])]
        ]

    def filter_by_date_range(self, start_date: str = None, end_date: str = None) -> List[Dict]:
        """Filter occurrences by date range (format: DD.MM.YYYY)."""
        filtered = []

        for occ in self.occurrences:
            match_msg = occ.get('match_message', {})
            date_title = match_msg.get('date_title', '')

            if not date_title:
                continue

            # Simple string comparison works for DD.MM.YYYY format
            if start_date and date_title < start_date:
                continue
            if end_date and date_title > end_date:
                continue

            filtered.append(occ)

        return filtered

    def extract_sentiment_signals(self, occurrence: Dict) -> Dict[str, List[str]]:
        """Extract sentiment signals from a conversation."""
        signals = {
            'positive': [],
            'negative': [],
            'neutral': [],
            'questions': []
        }

        # Patterns for sentiment detection
        positive_patterns = [
            r'\b(love|great|awesome|perfect|excellent|amazing|works well|easy|simple)\b',
            r'\b(recommend|should use|works great|just works)\b',
            r'!+'
        ]

        negative_patterns = [
            r'\b(unfortunately|sigh|bah|failed|doesn\'t work|broken|issue|problem)\b',
            r'\b(annoying|frustrating|struggle|difficult|complex)\b',
            r'\b(gave up|didn\'t work|not working)\b'
        ]

        question_patterns = [
            r'\b(how do i|can you|does anyone|is there a way)\b',
            r'\?'
        ]

        context_messages = occurrence.get('context_messages', [])

        for msg in context_messages:
            text = msg.get('text', '').lower()

            if not text:
                continue

            # Check patterns
            is_positive = any(re.search(p, text, re.IGNORECASE) for p in positive_patterns)
            is_negative = any(re.search(p, text, re.IGNORECASE) for p in negative_patterns)
            is_question = any(re.search(p, text, re.IGNORECASE) for p in question_patterns)

            if is_question:
                signals['questions'].append(msg.get('text', ''))
            elif is_positive:
                signals['positive'].append(msg.get('text', ''))
            elif is_negative:
                signals['negative'].append(msg.get('text', ''))
            else:
                signals['neutral'].append(msg.get('text', ''))

        return signals

    def identify_comparisons(self, competitors: List[str]) -> List[Dict]:
        """Identify conversations that compare with competitors."""
        comparisons = []

        for occ in self.occurrences:
            match_msg = occ.get('match_message', {})
            text = match_msg.get('text', '').lower()

            # Check if competitors are mentioned
            mentioned_competitors = [
                comp for comp in competitors
                if comp.lower() in text
            ]

            if mentioned_competitors:
                comparisons.append({
                    'occurrence': occ,
                    'competitors_mentioned': mentioned_competitors,
                    'date': match_msg.get('date_title', ''),
                    'text': match_msg.get('text', '')
                })

        return comparisons

    def extract_pain_points(self) -> List[Dict]:
        """Extract pain points from conversations."""
        pain_points = []

        frustration_keywords = [
            'unfortunately', 'sigh', 'bah', 'failed', 'doesn\'t work',
            'broken', 'issue', 'problem', 'annoying', 'frustrating',
            'struggle', 'difficult', 'complex', 'gave up', 'workaround'
        ]

        for occ in self.occurrences:
            context_messages = occ.get('context_messages', [])

            for msg in context_messages:
                text = msg.get('text', '').lower()

                if not text:
                    continue

                # Check for frustration keywords
                for keyword in frustration_keywords:
                    if keyword in text:
                        pain_points.append({
                            'text': msg.get('text', ''),
                            'date': msg.get('date_title', ''),
                            'keyword': keyword,
                            'occurrence_index': self.occurrences.index(occ)
                        })
                        break

        return pain_points

    def extract_feature_requests(self) -> List[Dict]:
        """Extract feature requests from conversations."""
        requests = []

        request_patterns = [
            r'\b(wish|would be nice|need|looking for|want|hope)\b',
            r'\b(can it|does it|is there)\b',
            r'\b(should have|should be able to|would love)\b'
        ]

        for occ in self.occurrences:
            context_messages = occ.get('context_messages', [])

            for msg in context_messages:
                text = msg.get('text', '')

                if not text:
                    continue

                # Check for request patterns
                for pattern in request_patterns:
                    if re.search(pattern, text, re.IGNORECASE):
                        requests.append({
                            'text': text,
                            'date': msg.get('date_title', ''),
                            'pattern_matched': pattern,
                            'occurrence_index': self.occurrences.index(occ)
                        })
                        break

        return requests

    def extract_success_stories(self) -> List[Dict]:
        """Extract success stories and positive outcomes."""
        success_stories = []

        success_patterns = [
            r'\b(works great|love|perfect|excellent|amazing)\b',
            r'\b(got it working|just worked|works out of the box)\b',
            r'\b(recommend|should use|highly recommend)\b',
            r'\b(solved|fixed|no longer have to)\b'
        ]

        for occ in self.occurrences:
            context_messages = occ.get('context_messages', [])

            for msg in context_messages:
                text = msg.get('text', '')

                if not text:
                    continue

                # Check for success patterns
                for pattern in success_patterns:
                    if re.search(pattern, text, re.IGNORECASE):
                        success_stories.append({
                            'text': text,
                            'date': msg.get('date_title', ''),
                            'pattern_matched': pattern,
                            'occurrence_index': self.occurrences.index(occ)
                        })
                        break

        return success_stories

    def get_summary_stats(self) -> Dict:
        """Get summary statistics about the loaded results."""
        total_messages = sum(
            occ.get('total_messages_in_context', 0)
            for occ in self.occurrences
        )

        first_date, last_date = self.get_date_range()
        term_freq = self.get_term_frequency()

        return {
            'total_occurrences': len(self.occurrences),
            'total_context_messages': total_messages,
            'date_range': {
                'first': first_date,
                'last': last_date
            },
            'term_frequency': term_freq,
            'results_directory': str(self.results_dir)
        }

    def generate_report(self, output_file: str = None) -> Dict:
        """Generate a comprehensive analysis report."""
        report = {
            'summary': self.get_summary_stats(),
            'sentiment': self._analyze_sentiment(),
            'pain_points': self.extract_pain_points()[:10],  # Top 10
            'feature_requests': self.extract_feature_requests()[:10],  # Top 10
            'success_stories': self.extract_success_stories()[:10],  # Top 10
        }

        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(report, f, indent=2, ensure_ascii=False)
            print(f"Report saved to {output_file}")

        return report

    def _analyze_sentiment(self) -> Dict:
        """Analyze overall sentiment across all occurrences."""
        all_signals = {
            'positive': [],
            'negative': [],
            'neutral': [],
            'questions': []
        }

        for occ in self.occurrences:
            signals = self.extract_sentiment_signals(occ)
            for key in all_signals:
                all_signals[key].extend(signals[key])

        total = sum(len(v) for v in all_signals.values())

        return {
            'positive_count': len(all_signals['positive']),
            'negative_count': len(all_signals['negative']),
            'neutral_count': len(all_signals['neutral']),
            'questions_count': len(all_signals['questions']),
            'positive_percent': round(len(all_signals['positive']) / total * 100, 1) if total > 0 else 0,
            'negative_percent': round(len(all_signals['negative']) / total * 100, 1) if total > 0 else 0,
        }


def analyze_directory(directory: str, output_file: str = None) -> Dict:
    """
    Convenience function to analyze a results directory.

    Args:
        directory: Path to results directory
        output_file: Optional path to save report JSON

    Returns:
        Analysis report dictionary
    """
    analyzer = MessageAnalyzer(directory)
    return analyzer.generate_report(output_file)


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python message_analyzer_lib.py <results_directory> [output_file]")
        sys.exit(1)

    results_dir = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None

    report = analyze_directory(results_dir, output_file)

    print("\n=== Analysis Summary ===")
    print(f"Total occurrences: {report['summary']['total_occurrences']}")
    print(f"Date range: {report['summary']['date_range']['first']} - {report['summary']['date_range']['last']}")
    print(f"\nSentiment:")
    print(f"  Positive: {report['sentiment']['positive_percent']}%")
    print(f"  Negative: {report['sentiment']['negative_percent']}%")
    print(f"\nPain points found: {len(report['pain_points'])}")
    print(f"Feature requests found: {len(report['feature_requests'])}")
    print(f"Success stories found: {len(report['success_stories'])}")
