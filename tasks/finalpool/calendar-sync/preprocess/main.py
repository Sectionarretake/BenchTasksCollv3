#!/usr/bin/env python3
"""Preprocessing entry point for the calendar-sync task."""
import sys

def preprocess() -> int:
    print("[preprocess] calendar-sync: workspace ready.")
    return 0

if __name__ == "__main__":
    sys.exit(preprocess())
