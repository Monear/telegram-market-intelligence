#!/usr/bin/env python3
"""
Search for 'tailscale' mentions in message HTML files and extract context.
For each occurrence, extracts 10 messages before and 20 messages after.
Outputs results as individual JSON files.
"""

import os
import re
import json
import glob
from pathlib import Path
from html.parser import HTMLParser
from typing import List, Dict, Optional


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


def search_tailscale(messages: List[Dict], context_before: int = 10, context_after: int = 20) -> List[Dict]:
    """
    Search for 'tailscale' in messages and return occurrences with context.

    Args:
        messages: List of all messages
        context_before: Number of messages to include before match
        context_after: Number of messages to include after match

    Returns:
        List of dictionaries, each containing one occurrence with context
    """
    occurrences = []

    for i, msg in enumerate(messages):
        text = msg.get('text', '')

        # Case-insensitive search for 'tailscale'
        if re.search(r'tailscale', text, re.IGNORECASE):
            # Calculate context window
            start_idx = max(0, i - context_before)
            end_idx = min(len(messages), i + context_after + 1)

            occurrence = {
                'match_index': i,
                'match_message': msg,
                'context_messages': messages[start_idx:end_idx],
                'context_start_index': start_idx,
                'context_end_index': end_idx,
                'messages_before': i - start_idx,
                'messages_after': end_idx - i - 1,
                'total_messages_in_context': end_idx - start_idx
            }

            occurrences.append(occurrence)

    return occurrences


def main():
    """Main function to search all message files for 'tailscale'."""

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

    # Parse all messages from all files
    all_messages = []
    for filepath in message_files:
        print(f"Parsing {os.path.basename(filepath)}...")
        messages = parse_message_file(filepath)
        all_messages.extend(messages)

    print(f"\nTotal messages parsed: {len(all_messages)}")

    # Search for tailscale
    print("\nSearching for 'tailscale' mentions...")
    occurrences = search_tailscale(all_messages, context_before=10, context_after=20)

    print(f"Found {len(occurrences)} occurrences of 'tailscale'\n")

    # Create output directory in data/
    output_dir = base_dir / "data" / "tailscale_search_results"
    output_dir.mkdir(exist_ok=True)

    # Save each occurrence to a separate JSON file
    for idx, occurrence in enumerate(occurrences, 1):
        output_file = output_dir / f"occurrence_{idx:03d}.json"

        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(occurrence, f, indent=2, ensure_ascii=False)

        match_msg = occurrence['match_message']
        print(f"Occurrence {idx}:")
        print(f"  File: {output_file}")
        print(f"  From: {match_msg.get('from', 'Unknown')}")
        print(f"  Date: {match_msg.get('date_title', match_msg.get('date', 'Unknown'))}")
        print(f"  Text preview: {match_msg.get('text', '')[:100]}...")
        print(f"  Context: {occurrence['messages_before']} messages before, "
              f"{occurrence['messages_after']} messages after")
        print()

    print(f"\nResults saved to: {output_dir}")
    print(f"Total JSON files created: {len(occurrences)}")


if __name__ == "__main__":
    main()
