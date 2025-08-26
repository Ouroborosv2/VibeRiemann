#!/usr/bin/env python3
"""
Experiment Template
===================
Copy this file to start a new experiment!

Experiment Name: [Your Experiment Name]
Date: [Date]
Hypothesis: [What you're testing]
Expected Result: [What you think will happen]
"""

import sys
import os
sys.path.append('..')  # Access to core modules

import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime

# Import core modules as needed
from core.fundamentals import PrimeFundamentals
from core.counting import PrimeCounter
from core.approximations import PrimeApproximations

# Initialize what you need
pf = PrimeFundamentals()
counter = PrimeCounter()
approx = PrimeApproximations()

# ============================================
# EXPERIMENT SETUP
# ============================================

EXPERIMENT_NAME = "My Hypothesis Test"
OUTPUT_DIR = "results/plots/"

def setup():
    """Setup experiment environment."""
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
    
    print("="*60)
    print(f" EXPERIMENT: {EXPERIMENT_NAME} ".center(60))
    print("="*60)
    print(f"Started: {datetime.now()}\n")

# ============================================
# HYPOTHESIS
# ============================================

def state_hypothesis():
    """Clearly state what you're testing."""
    hypothesis = """
    HYPOTHESIS:
    -----------
    [State your hypothesis here]
    
    For example:
    - "Prime gaps follow a specific distribution"
    - "A modified Li(x) formula works better for x < 1000"
    - "Twin primes have a pattern in their positions"
    
    REASONING:
    ----------
    [Why do you think this might be true?]
    
    TEST METHOD:
    ------------
    [How will you test this?]
    """
    print(hypothesis)
    return hypothesis

# ============================================
# EXPERIMENT CODE
# ============================================

def run_experiment():
    """Your experiment code here."""
    
    print("\nRUNNING EXPERIMENT...")
    print("-"*40)
    
    # Example: Test something about primes
    test_range = 1000
    primes = pf.sieve_of_eratosthenes(test_range)
    
    # Your experimental code here
    # ...
    
    # Example analysis
    result = {
        'prime_count': len(primes),
        'density': len(primes) / test_range,
        # Add your measurements
    }
    
    return result

def analyze_results(result):
    """Analyze and interpret your results."""
    
    print("\nANALYSIS:")
    print("-"*40)
    
    # Your analysis here
    for key, value in result.items():
        print(f"{key}: {value}")
    
    # Create visualizations if needed
    # plt.figure(figsize=(10, 6))
    # ... your plots ...
    # plt.savefig(f"{OUTPUT_DIR}{EXPERIMENT_NAME}_{datetime.now():%Y%m%d_%H%M%S}.png")
    
    return None

def draw_conclusions():
    """What did you learn?"""
    
    conclusions = """
    CONCLUSIONS:
    ------------
    
    1. HYPOTHESIS STATUS: [Confirmed/Rejected/Inconclusive]
    
    2. KEY FINDINGS:
       - [Finding 1]
       - [Finding 2]
    
    3. SURPRISES:
       - [Unexpected result]
    
    4. NEXT STEPS:
       - [What to test next]
    
    5. QUESTIONS RAISED:
       - [New questions from this experiment]
    """
    
    print("\n" + conclusions)
    return conclusions

# ============================================
# HELPER FUNCTIONS
# ============================================

def save_results(hypothesis, results, conclusions):
    """Save experiment results to file."""
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"results/{EXPERIMENT_NAME.replace(' ', '_')}_{timestamp}.txt"
    
    with open(filename, 'w') as f:
        f.write(f"EXPERIMENT: {EXPERIMENT_NAME}\n")
        f.write(f"Date: {datetime.now()}\n")
        f.write("="*60 + "\n\n")
        f.write(hypothesis + "\n\n")
        f.write("RESULTS:\n")
        f.write(str(results) + "\n\n")
        f.write(conclusions)
    
    print(f"\nResults saved to: {filename}")

# ============================================
# MAIN EXECUTION
# ============================================

def main():
    """Run the complete experiment."""
    
    # Setup
    setup()
    
    # State hypothesis
    hypothesis = state_hypothesis()
    
    # Run experiment
    results = run_experiment()
    
    # Analyze
    analyze_results(results)
    
    # Conclusions
    conclusions = draw_conclusions()
    
    # Save if interesting
    save_to_file = input("\nSave results? (y/n): ").lower() == 'y'
    if save_to_file:
        save_results(hypothesis, results, conclusions)
    
    print("\n" + "="*60)
    print(" EXPERIMENT COMPLETE ".center(60))
    print("="*60)

if __name__ == "__main__":
    main()