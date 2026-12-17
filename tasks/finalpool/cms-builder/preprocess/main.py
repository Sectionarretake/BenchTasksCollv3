#!/usr/bin/env python3
# Preprocessing entry point for the cms-builder task.
import sys

def preprocess():
    print("[preprocess] cms-builder: workspace ready.")
    return 0

if __name__ == "__main__":
    sys.exit(preprocess())
