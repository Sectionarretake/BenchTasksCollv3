#!/usr/bin/env python3
# Preprocessing entry point for the monitoring-agent task.
import sys

def preprocess():
    print("[preprocess] monitoring-agent: workspace ready.")
    return 0

if __name__ == "__main__":
    sys.exit(preprocess())
