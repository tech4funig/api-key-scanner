"""
API Key and Password Scanner
A simple tool that looks for common patterns of exposed credentials in text files.
"""

import os
import re
from pathlib import Path
from typing import List, Dict


def scan_file(filename: str) -> List[Dict]:
    """
    Scan a single file for potential secrets.
    Returns a list of found secrets with their positions.
    """
    print(f"  Scanning: {filename}")
    findings = []

    try:
        # Read the file content
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()

        # Define patterns to look for
        # Format: (pattern_string, description)
        patterns = [
            (r'[A-Za-z0-9_\-]{20,}', 'Long alphanumeric string (potential API key)'),
            (r'API[_\s]?KEY[_\s]?[:=]\s*["\']?[A-Za-z0-9\-_\.]+["\']?', 'API Key declaration'),
            (r'PRIVATE[_\s]?KEY[_\s]?[:=]\s*["\']?[A-Za-z0-9\-_\.]+["\']?', 'Private Key declaration'),
            (r'password\s*[:=]\s*["\']?[^\s"\']+["\']?', 'Password declaration'),
            (r'api[_\s]?key[_\s]?[:=]\s*["\']?[^\s"\']+["\']?', 'API key lowercase'),
        ]

        # Search for patterns
        for pattern, description in patterns:
            matches = re.finditer(pattern, content, re.IGNORECASE)
            for match in matches:
                # Find the line number and column
                preview = content[:match.start()]
                lines = preview.split('\n')
                line_number = len(lines)
                column = len(lines[-1]) + 1

                positions = {
                    'filename': filename,
                    'line_number': line_number,
                    'column': column,
                    'text': match.group(),
                    'description': description
                }
                findings.append(positions)

    except Exception as e:
        print(f"    ⚠️  Error reading {filename}: {e}")

    return findings


def scan_directory(directory: str) -> List[Dict]:
    """
    Recursively scan a directory for files with secrets.
    """
    print(f"\n🔍 Scanning directory: {directory}\n")
    print("=" * 60)

    all_findings = []

    # Walk through all files in the directory
    for root, dirs, files in os.walk(directory):
        for filename in files:
            # Only scan text files (ignore binary files)
            if filename.endswith(('.txt', '.py', '.js', '.html', '.json', '.md', '.env')):
                file_path = os.path.join(root, filename)

                # Scan the file
                findings = scan_file(file_path)
                if findings:
                    all_findings.extend(findings)
                    print(f"\n    🔓 Found {len(findings)} potential secrets:")
                    for finding in findings:
                        print(f"      - Line {finding['line_number']}: {finding['description']}")
                        print(f"        Text: '{finding['text']}'...")

    print("\n" + "=" * 60)
    return all_findings


def main():
    """
    Main function to run the scanner.
    """
    print("\n🔐 API Key and Password Scanner")
    print("Scanning for commonly exposed credential patterns...\n")

    # Get the current directory
    current_dir = os.getcwd()

    # Scan the directory
    findings = scan_directory(current_dir)

    # Print summary
    print(f"\n📊 Scan complete: Found {len(findings)} potential secrets across files")

    if findings:
        print("\n⚠️  These patterns could indicate leaked secrets!")
        print("In a real deployment, you would want to:")
        print("  1. Immediately revoke these credentials")
        print("  2. Rotate any affected keys")
        print("  3. Use a more sophisticated scanning tool for production")
    else:
        print("\n✅ No obvious secrets found in the scanned files")


if __name__ == "__main__":
    main()
