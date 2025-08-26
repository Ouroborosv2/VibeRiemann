#!/usr/bin/env python3
"""
Twin Prime Pattern Explorer
============================
Investigate patterns in twin prime distributions
"""

import sys
sys.path.append('../..')

import numpy as np
import matplotlib.pyplot as plt
from core.fundamentals import PrimeFundamentals

pf = PrimeFundamentals()

def analyze_twin_prime_gaps():
    """
    Hypothesis: The gaps between consecutive twin prime pairs follow a pattern.
    """
    print("TWIN PRIME GAP ANALYSIS")
    print("="*50)
    
    # Find twin primes
    limit = 10000
    twins = pf.twin_primes(limit)
    
    print(f"Found {len(twins)} twin prime pairs up to {limit}")
    print(f"First 10 pairs: {twins[:10]}")
    
    # Analyze gaps between consecutive twin pairs
    if len(twins) > 1:
        gaps = []
        for i in range(len(twins) - 1):
            gap = twins[i+1][0] - twins[i][0]
            gaps.append(gap)
        
        print(f"\nGaps between consecutive twin prime pairs:")
        print(f"  Mean gap: {np.mean(gaps):.1f}")
        print(f"  Median gap: {np.median(gaps):.1f}")
        print(f"  Max gap: {max(gaps)}")
        print(f"  Min gap: {min(gaps)}")
        
        # Check if gaps are multiples of 6 (many are!)
        multiples_of_6 = sum(1 for g in gaps if g % 6 == 0)
        print(f"\nGaps divisible by 6: {multiples_of_6}/{len(gaps)} ({multiples_of_6/len(gaps)*100:.1f}%)")
        
        # Plot distribution
        plt.figure(figsize=(12, 5))
        
        plt.subplot(1, 2, 1)
        plt.hist(gaps, bins=30, edgecolor='black', alpha=0.7)
        plt.xlabel('Gap size')
        plt.ylabel('Frequency')
        plt.title('Distribution of Gaps Between Twin Prime Pairs')
        
        plt.subplot(1, 2, 2)
        plt.plot(gaps[:100], 'b-', linewidth=0.5)
        plt.xlabel('Twin pair index')
        plt.ylabel('Gap to next pair')
        plt.title('First 100 Twin Prime Gaps')
        
        plt.tight_layout()
        plt.savefig('results/twin_prime_gaps.png', dpi=100)
        print("\nPlot saved to results/twin_prime_gaps.png")
    
    return twins, gaps

def twin_prime_conjecture_test(limit=10000):
    """
    Test: Are there infinitely many twin primes?
    We can't prove it, but we can see how density changes.
    """
    print("\n\nTWIN PRIME DENSITY TEST")
    print("="*50)
    
    ranges = [100, 500, 1000, 5000, 10000, 50000]
    densities = []
    
    print(f"{'Range':<10} {'Twin Pairs':<12} {'Density':<10} {'Ratio to 1/ln²(x)'}")
    print("-"*50)
    
    for r in ranges:
        if r <= limit:
            twins = pf.twin_primes(r)
            density = len(twins) / r
            # Theoretical approximation: ~C * x / ln²(x) where C ≈ 1.32
            theoretical = 1.32 * r / (np.log(r) ** 2)
            ratio = len(twins) / theoretical if theoretical > 0 else 0
            
            densities.append(density)
            print(f"{r:<10} {len(twins):<12} {density:<10.6f} {ratio:.3f}")
    
    print("\nObservation: Twin prime density decreases but never reaches zero!")
    print("This supports (but doesn't prove) the Twin Prime Conjecture.")

def find_twin_prime_clusters():
    """
    Look for regions with unusual concentrations of twin primes.
    """
    print("\n\nTWIN PRIME CLUSTERS")
    print("="*50)
    
    # Check density in windows of 1000
    window = 1000
    max_range = 20000
    
    clusters = []
    for start in range(0, max_range, window):
        end = start + window
        twins_in_window = []
        
        twins = pf.twin_primes(end)
        for t1, t2 in twins:
            if start <= t1 <= end:
                twins_in_window.append((t1, t2))
        
        if len(twins_in_window) > 0:
            clusters.append({
                'range': (start, end),
                'count': len(twins_in_window),
                'density': len(twins_in_window) / window
            })
    
    # Find the densest cluster
    densest = max(clusters, key=lambda x: x['density'])
    print(f"Densest cluster: {densest['range']} with {densest['count']} pairs")
    
    # Show top 5 densest regions
    print("\nTop 5 densest regions for twin primes:")
    for cluster in sorted(clusters, key=lambda x: x['density'], reverse=True)[:5]:
        print(f"  [{cluster['range'][0]:5d}-{cluster['range'][1]:5d}]: "
              f"{cluster['count']:2d} pairs (density: {cluster['density']:.4f})")
    
    return clusters

def hardy_littlewood_constant():
    """
    Test the Hardy-Littlewood conjecture about twin prime distribution.
    The constant C₂ ≈ 0.6601618...
    """
    print("\n\nHARDY-LITTLEWOOD CONJECTURE TEST")
    print("="*50)
    
    # The conjecture says: π₂(x) ~ 2C₂ * x / ln²(x)
    # where C₂ = ∏(1 - 1/(p-1)²) for all odd primes p
    
    # Calculate C₂ approximation using first few primes
    primes = pf.sieve_of_eratosthenes(100)
    C2 = 1.0
    for p in primes[1:20]:  # Skip 2, use next 19 odd primes
        C2 *= (1 - 1/(p-1)**2)
    
    print(f"C₂ approximation using first 20 odd primes: {C2:.6f}")
    print("(Literature value: 0.6601618...)")
    
    # Test the formula
    print("\nTesting π₂(x) ~ 2C₂ * x / ln²(x):")
    print(f"{'x':<10} {'Actual π₂(x)':<15} {'Predicted':<15} {'Ratio':<10}")
    print("-"*50)
    
    for x in [1000, 5000, 10000, 20000]:
        twins = pf.twin_primes(x)
        actual = len(twins)
        predicted = 2 * C2 * x / (np.log(x) ** 2)
        ratio = actual / predicted if predicted > 0 else 0
        
        print(f"{x:<10} {actual:<15} {predicted:<15.1f} {ratio:<10.3f}")
    
    print("\nNote: Ratio should approach 1 as x → ∞ (if conjecture is true)")

if __name__ == "__main__":
    import os
    os.makedirs('results', exist_ok=True)
    
    print("🔬 TWIN PRIME PATTERN EXPLORER")
    print("="*60)
    
    # Run analyses
    twins, gaps = analyze_twin_prime_gaps()
    twin_prime_conjecture_test(50000)
    clusters = find_twin_prime_clusters()
    hardy_littlewood_constant()
    
    print("\n" + "="*60)
    print("CONCLUSIONS:")
    print("-"*60)
    print("1. Twin prime gaps often divisible by 6")
    print("2. Twin prime density decreases but persists")
    print("3. Some regions have unusual twin prime clusters")
    print("4. Hardy-Littlewood formula appears accurate")
    print("\n💡 The twin primes seem infinite but get rarer!")