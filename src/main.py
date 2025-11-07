#!/usr/bin/env python3
"""
Main entry point for the MediMind application.
This script demonstrates the adherence prediction functionality.
"""

# Add the src directory to the Python path
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from model.coach import predict_adherence

def main():
    # Example usage
    # Day: 3 (Thursday), Mood: 1 (tired), Energy: 5
    message = predict_adherence(3, 1, 5)
    print(message)

if __name__ == "__main__":
    main()
