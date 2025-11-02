#!/usr/bin/env python3
"""
Search for networking-related discussions in message HTML files and extract context.
For each occurrence, extracts messages with context, filtering out empty messages.
Outputs results as individual JSON files.
"""

import os
import re
import json
import glob
from pathlib import Path
from html.parser import HTMLParser
from typing import List, Dict, Optional, Set


# Networking-related search terms
# Format: (term, use_word_boundary)
SEARCH_TERMS = [
    ('tailscale', False),
    ('headscale', False),
    ('wireguard', False),
    ('zerotier', False),
    ('vpn', True),  # Word boundary to avoid "vpnc" etc
    ('networking', False),
    ('subnet', False),
    ('firewall', False),
    ('router', True),  # Word boundary
    ('nat traversal', False),  # More specific NAT terms
    ('nat punching', False),
    ('port forwarding', False),
    ('tunnel', True),  # Word boundary to avoid "channel"
    ('mesh network', False),
    ('peer-to-peer', False),
    ('p2p network', False),
    ('exit node', False),  # Tailscale specific
    ('relay server', False),
    ('derp server', False),  # Tailscale specific
]


class MessageParser(HTMLParser):
    """Parse HTML message files to extract individual messages."""

    def __init__(self):
        super().__init__()
        self.messages = []
        self.current_message = {}
        self.current_tag = None
        self.in_message = False
        self.in_from_name = False
        self.in_text = False
        self.in_date = False

    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)

        # Check if we're entering a message div
        if tag == 'div':
            classes = attrs_dict.get('class', '')
            msg_id = attrs_dict.get('id', '')

            if 'message' in classes and msg_id:
                self.in_message = True
                self.current_message = {
                    'id': msg_id,
                    'from': '',
                    'text': '',
                    'date': '',
                    'title': attrs_dict.get('title', '')
                }
            elif self.in_message:
                if 'from_name' in classes:
                    self.in_from_name = True
                elif 'text' in classes:
                    self.in_text = True
                elif 'date' in classes:
                    self.in_date = True
                    self.current_message['date_title'] = attrs_dict.get('title', '')

    def handle_endtag(self, tag):
        if tag == 'div':
            if self.in_from_name:
                self.in_from_name = False
            elif self.in_text:
                self.in_text = False
            elif self.in_date:
                self.in_date = False
            elif self.in_message:
                # End of message, save it
                if self.current_message.get('id'):
                    self.messages.append(self.current_message.copy())
                self.in_message = False
                self.current_message = {}

    def handle_data(self, data):
        data = data.strip()
        if not data:
            return

        if self.in_from_name:
            self.current_message['from'] += data
        elif self.in_text:
            self.current_message['text'] += data
        elif self.in_date and not self.current_message['date']:
            self.current_message['date'] = data


def parse_message_file(filepath: str) -> List[Dict]:
    """Parse a single message HTML file and return list of messages."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        parser = MessageParser()
        parser.feed(content)

        # Add source file to each message
        for msg in parser.messages:
            msg['source_file'] = os.path.basename(filepath)

        return parser.messages
    except Exception as e:
        print(f"Error parsing {filepath}: {e}")
        return []


def has_content(message: Dict) -> bool:
    """Check if a message has actual text content."""
    text = message.get('text', '').strip()
    return len(text) > 0


def find_matching_terms(text: str, search_terms: List[tuple]) -> List[str]:
    """Find which search terms match in the given text.

    Args:
        text: The text to search in
        search_terms: List of tuples (term, use_word_boundary)

    Returns:
        List of matching terms
    """
    matches = []
    text_lower = text.lower()

    for term, use_word_boundary in search_terms:
        if use_word_boundary:
            # Use word boundary regex for exact word matching
            pattern = r'\b' + re.escape(term.lower()) + r'\b'
            if re.search(pattern, text_lower):
                matches.append(term)
        else:
            # Simple substring search
            if term.lower() in text_lower:
                matches.append(term)

    return matches


def search_networking(
    messages: List[Dict],
    search_terms: List[str] = SEARCH_TERMS,
    context_before: int = 10,
    context_after: int = 20,
    filter_empty: bool = True
) -> List[Dict]:
    """
    Search for networking-related terms in messages and return occurrences with context.

    Args:
        messages: List of all messages
        search_terms: List of terms to search for
        context_before: Number of messages to include before match
        context_after: Number of messages to include after match
        filter_empty: If True, filter out empty messages from context

    Returns:
        List of dictionaries, each containing one occurrence with context
    """
    occurrences = []
    processed_indices = set()  # Track which messages we've already processed

    for i, msg in enumerate(messages):
        # Skip if we've already processed this message as a match
        if i in processed_indices:
            continue

        text = msg.get('text', '')

        # Find matching terms
        matched_terms = find_matching_terms(text, search_terms)

        if matched_terms:
            # Mark this index as processed
            processed_indices.add(i)

            # Calculate context window
            start_idx = max(0, i - context_before)
            end_idx = min(len(messages), i + context_after + 1)

            # Get context messages
            context_messages = messages[start_idx:end_idx]

            # Filter empty messages if requested
            if filter_empty:
                context_messages_filtered = [m for m in context_messages if has_content(m)]
            else:
                context_messages_filtered = context_messages

            occurrence = {
                'match_index': i,
                'matched_terms': matched_terms,
                'match_message': msg,
                'context_messages': context_messages_filtered,
                'context_start_index': start_idx,
                'context_end_index': end_idx,
                'messages_before': i - start_idx,
                'messages_after': end_idx - i - 1,
                'total_messages_in_context': len(context_messages_filtered),
                'filtered_empty_messages': filter_empty
            }

            occurrences.append(occurrence)

    return occurrences


def main():
    """Main function to search all message files for networking-related discussions."""

    # Get project root directory (parent of src/)
    base_dir = Path(__file__).parent.parent

    # Find all message HTML files in data/downloaded_messages/
    pattern = str(base_dir / "data" / "downloaded_messages" / "messages*.html")
    message_files = sorted(glob.glob(pattern), key=lambda x: (
        int(re.search(r'messages(\d+)\.html', x).group(1)) if re.search(r'messages(\d+)\.html', x) else 0
    ))

    # Also include the base messages.html file
    base_messages = str(base_dir / "data" / "downloaded_messages" / "messages.html")
    if os.path.exists(base_messages) and base_messages not in message_files:
        message_files.insert(0, base_messages)

    print(f"Found {len(message_files)} message files")
    term_names = [term for term, _ in SEARCH_TERMS]
    print(f"\nSearching for networking terms: {', '.join(term_names)}\n")

    # Parse all messages from all files
    all_messages = []
    for filepath in message_files:
        print(f"Parsing {os.path.basename(filepath)}...")
        messages = parse_message_file(filepath)
        all_messages.extend(messages)

    print(f"\nTotal messages parsed: {len(all_messages)}")

    # Search for networking-related discussions
    print("\nSearching for networking-related discussions...")
    occurrences = search_networking(
        all_messages,
        search_terms=SEARCH_TERMS,
        context_before=10,
        context_after=20,
        filter_empty=True
    )

    print(f"Found {len(occurrences)} occurrences of networking terms\n")

    # Create output directory in data/
    output_dir = base_dir / "data" / "networking_search_results"
    output_dir.mkdir(exist_ok=True)

    # Save each occurrence to a separate JSON file
    for idx, occurrence in enumerate(occurrences, 1):
        output_file = output_dir / f"occurrence_{idx:04d}.json"

        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(occurrence, f, indent=2, ensure_ascii=False)

        match_msg = occurrence['match_message']
        print(f"Occurrence {idx}:")
        print(f"  File: {output_file}")
        print(f"  Matched terms: {', '.join(occurrence['matched_terms'])}")
        print(f"  From: {match_msg.get('from', 'Unknown')}")
        print(f"  Date: {match_msg.get('date_title', match_msg.get('date', 'Unknown'))}")
        print(f"  Text preview: {match_msg.get('text', '')[:100]}...")
        print(f"  Context: {occurrence['total_messages_in_context']} non-empty messages")
        print()

    print(f"\nResults saved to: {output_dir}")
    print(f"Total JSON files created: {len(occurrences)}")

    # Print summary statistics
    print("\n=== Summary Statistics ===")
    term_counts = {}
    for occ in occurrences:
        for term in occ['matched_terms']:
            term_counts[term] = term_counts.get(term, 0) + 1

    print("\nOccurrences by search term:")
    for term, count in sorted(term_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"  {term}: {count}")


if __name__ == "__main__":
    main()
