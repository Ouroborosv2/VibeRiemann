#!/usr/bin/env python3
"""
Quick test of visualization capabilities without long computations.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import numpy as np

from core.fundamentals import PrimeFundamentals
from core.counting import PrimeCounter
from core.approximations import PrimeApproximations

def quick_test():
    """Quick test of basic visualizations."""
    
    print("Testing Prime Number Visualizations")
    print("=" * 50)
    
    # Initialize components
    pf = PrimeFundamentals()
    counter = PrimeCounter()
    approx = PrimeApproximations()
    
    # Test 1: Small prime staircase
    print("\n1. Creating small prime staircase...")
    x_values = list(range(2, 101))
    pi_values = [counter.prime_pi(x) for x in x_values]
    li_values = [approx.logarithmic_integral(x) for x in x_values]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(x_values, pi_values, 'k-', linewidth=2, label='π(x) actual')
    ax.plot(x_values, li_values, 'r--', linewidth=1, label='Li(x)')
    ax.set_xlabel('x')
    ax.set_ylabel('Prime count')
    ax.set_title('Prime Counting Function (Small Scale)')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    plt.savefig('test_prime_staircase.png', dpi=100, bbox_inches='tight')
    print("   Saved: test_prime_staircase.png")
    plt.close()
    
    # Test 2: Error oscillation
    print("\n2. Creating error plot...")
    errors = [li - pi for li, pi in zip(li_values, pi_values)]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(x_values, errors, 'g-', linewidth=1)
    ax.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
    ax.fill_between(x_values, 0, errors, alpha=0.3, color='green')
    ax.set_xlabel('x')
    ax.set_ylabel('Li(x) - π(x)')
    ax.set_title('Error Oscillation (Li(x) - π(x))')
    ax.grid(True, alpha=0.3)
    
    plt.savefig('test_error_oscillation.png', dpi=100, bbox_inches='tight')
    print("   Saved: test_error_oscillation.png")
    plt.close()
    
    # Test 3: Approximation comparison
    print("\n3. Creating approximation comparison...")
    test_values = [10, 20, 50, 100]
    
    print("\n   x    | π(x) | x/ln(x) | Li(x)  | Legendre")
    print("   " + "-" * 45)
    
    for x in test_values:
        actual = counter.prime_pi(x)
        naive = approx.naive_approximation(x)
        li = approx.logarithmic_integral(x)
        legendre = approx.legendre_approximation(x)
        
        print(f"   {x:4d} | {actual:4d} | {naive:7.2f} | {li:6.2f} | {legendre:7.2f}")
    
    # Test 4: Prime gaps
    print("\n4. Analyzing prime gaps...")
    primes = pf.sieve_of_eratosthenes(100)
    gaps = pf.prime_gaps(100)
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(range(len(gaps)), gaps, 'b-', linewidth=1)
    ax.set_xlabel('Prime index')
    ax.set_ylabel('Gap size')
    ax.set_title('Gaps Between Consecutive Primes (up to 100)')
    ax.grid(True, alpha=0.3)
    
    plt.savefig('test_prime_gaps.png', dpi=100, bbox_inches='tight')
    print("   Saved: test_prime_gaps.png")
    plt.close()
    
    print("\n" + "=" * 50)
    print("Quick test complete!")
    print("\nGenerated files:")
    print("  - test_prime_staircase.png")
    print("  - test_error_oscillation.png")
    print("  - test_prime_gaps.png")
    
    return True

if __name__ == "__main__":
    success = quick_test()
    
    if success:
        print("\n✓ All basic visualizations working!")
        print("\nTo run full visualization suite, use:")
        print("  python3 visualizations/riemann_plots.py")
        print("\nNote: Full suite may take several minutes due to")
        print("      complex calculations for the Riemann zeta function.")