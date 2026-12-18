#!/usr/bin/env python3
"""Offline reflection review of a locally saved HTML response. No network requests."""
import argparse
import json
from pathlib import Path
import re

BANNER = r"""
===========================================================================================================
 __  ______ ____  _            _   _     
 \ \/ / ___/ ___|| | ___ _   _| |_| |__  
  \  /\___ \___ \| |/ _ \ | | | __| '_ \ 
  /  \ ___) |__) | |  __/ |_| | |_| | | |
 /_/\_\____/____/|_|\___|\__,_|\__|_| |_|

   XSSleuth++  –  Enhanced XSS Scanner
===========================================================================================================
"""

def analyze(document, marker):
    # This only locates an ordinary marker in a previously saved document.
    if not re.fullmatch(r"[A-Za-z0-9_-]{3,80}", marker):
        raise ValueError("Choose a plain marker: letters, numbers, underscore or hyphen.")
    return {"marker": marker, "occurrences": document.count(marker),
            "reflected": marker in document, "assessment": "Not proof of XSS; review output encoding manually."}

def main():
    parser=argparse.ArgumentParser(description="XSSleuth++ offline reflection review")
    parser.add_argument("html_file", nargs="?", type=Path, help="Locally saved HTML response")
    parser.add_argument("--marker", default="REVIEW_MARKER", help="Plain text marker")
    parser.add_argument("--json-output", type=Path, help="Write the review as JSON")
    args=parser.parse_args()
    print(BANNER)
    if args.html_file is None:
        parser.print_help(); return
    try:
        report=analyze(args.html_file.read_text(encoding="utf-8"), args.marker)
        encoded=json.dumps(report, indent=2)
        print(encoded)
        if args.json_output: args.json_output.write_text(encoded+"\n", encoding="utf-8")
    except (OSError, ValueError) as exc: parser.error(str(exc))
if __name__ == "__main__": main()
