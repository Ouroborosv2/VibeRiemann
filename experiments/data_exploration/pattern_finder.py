#!/usr/bin/env python3
"""
Prime Pattern Finder
====================
Discover interesting patterns in prime numbers!
"""

import sys
sys.path.append('../..')

import numpy as np
import matplotlib.pyplot as plt
from collections import defaultdict
from core.fundamentals import PrimeFundamentals

pf = PrimeFundamentals()

class PatternFinder:
    """Tools for finding patterns in primes."""
    
    def __init__(self, limit=10000):
        self.limit = limit
        self.primes = pf.sieve_of_eratosthenes(limit)
        print(f"Loaded {len(self.primes)} primes up to {limit}")
    
    def digit_patterns(self):
        """Analyze digit patterns in primes."""
        print("\n" + "="*50)
        print("DIGIT PATTERN ANALYSIS")
        print("="*50)
        
        # Last digit distribution
        last_digits = defaultdict(int)
        for p in self.primes:
            last_digits[p % 10] += 1
        
        print("\nLast digit distribution:")
        total = len(self.primes)
        for digit in sorted(last_digits.keys()):
            count = last_digits[digit]
            pct = count / total * 100
            bar = "█" * int(pct)
            print(f"  {digit}: {count:4d} ({pct:5.1f}%) {bar}")
        
        # First digit distribution (Benford's Law?)
        first_digits = defaultdict(int)
        for p in self.primes:
            first = int(str(p)[0])
            first_digits[first] += 1
        
        print("\nFirst digit distribution:")
        for digit in sorted(first_digits.keys()):
            count = first_digits[digit]
            pct = count / total * 100
            # Benford's law prediction
            benford = np.log10(1 + 1/digit) * 100
            print(f"  {digit}: {count:4d} ({pct:5.1f}%) Benford: {benford:.1f}%")
        
        # Digit sum patterns
        print("\nDigit sum modulo 9 distribution:")
        digit_sums = defaultdict(int)
        for p in self.primes:
            s = sum(int(d) for d in str(p))
            digit_sums[s % 9] += 1
        
        for mod in sorted(digit_sums.keys()):
            count = digit_sums[mod]
            pct = count / total * 100
            print(f"  {mod}: {count:4d} ({pct:5.1f}%)")
        
        return last_digits, first_digits, digit_sums
    
    def gap_patterns(self):
        """Find patterns in prime gaps."""
        print("\n" + "="*50)
        print("GAP PATTERN ANALYSIS")
        print("="*50)
        
        gaps = pf.prime_gaps(self.limit)
        
        # Most common gaps
        gap_counts = defaultdict(int)
        for gap in gaps:
            gap_counts[gap] += 1
        
        print("\nMost common gaps:")
        for gap, count in sorted(gap_counts.items(), key=lambda x: x[1], reverse=True)[:10]:
            pct = count / len(gaps) * 100
            print(f"  Gap {gap:2d}: {count:4d} times ({pct:5.1f}%)")
        
        # Consecutive gap patterns
        print("\nConsecutive gap patterns (gap1, gap2):")
        consecutive = defaultdict(int)
        for i in range(len(gaps) - 1):
            pattern = (gaps[i], gaps[i+1])
            consecutive[pattern] += 1
        
        for pattern, count in sorted(consecutive.items(), key=lambda x: x[1], reverse=True)[:5]:
            print(f"  {pattern}: {count} times")
        
        # Gap records
        print("\nGap records (first occurrence of each gap size):")
        seen_gaps = set()
        records = []
        for i, gap in enumerate(gaps):
            if gap not in seen_gaps:
                seen_gaps.add(gap)
                if i < len(self.primes) - 1:
                    records.append((self.primes[i], gap))
        
        for prime, gap in sorted(records, key=lambda x: x[1])[:10]:
            print(f"  First gap of {gap:2d} after prime {prime}")
        
        return gaps, gap_counts
    
    def arithmetic_progressions(self):
        """Find arithmetic progressions in primes."""
        print("\n" + "="*50)
        print("ARITHMETIC PROGRESSIONS")
        print("="*50)
        
        # Find arithmetic progressions of length 3
        progressions = []
        prime_set = set(self.primes)
        
        for i, p1 in enumerate(self.primes):
            for j, p2 in enumerate(self.primes[i+1:], i+1):
                diff = p2 - p1
                p3 = p2 + diff
                if p3 in prime_set and p3 <= self.limit:
                    progressions.append((p1, p2, p3, diff))
        
        print(f"\nFound {len(progressions)} arithmetic progressions of length 3")
        
        # Show some examples
        print("\nExample progressions (p, p+d, p+2d):")
        for prog in progressions[:10]:
            p1, p2, p3, diff = prog
            print(f"  {p1}, {p2}, {p3} (difference: {diff})")
        
        # Most common differences
        diff_counts = defaultdict(int)
        for _, _, _, diff in progressions:
            diff_counts[diff] += 1
        
        print("\nMost common differences in progressions:")
        for diff, count in sorted(diff_counts.items(), key=lambda x: x[1], reverse=True)[:5]:
            print(f"  Difference {diff}: {count} progressions")
        
        return progressions
    
    def modular_patterns(self):
        """Analyze primes modulo various numbers."""
        print("\n" + "="*50)
        print("MODULAR PATTERNS")
        print("="*50)
        
        moduli = [4, 6, 8, 10, 12, 30]
        
        for mod in moduli:
            residues = defaultdict(int)
            for p in self.primes:
                residues[p % mod] += 1
            
            print(f"\nPrimes modulo {mod}:")
            total = len(self.primes)
            for r in sorted(residues.keys()):
                count = residues[r]
                pct = count / total * 100
                # Check if r and mod are coprime
                from math import gcd
                coprime = "✓" if gcd(r, mod) == 1 else "✗"
                print(f"  {r:2d} mod {mod}: {count:4d} ({pct:5.1f}%) coprime: {coprime}")
    
    def sophie_germain_primes(self):
        """Find Sophie Germain primes (p where 2p+1 is also prime)."""
        print("\n" + "="*50)
        print("SOPHIE GERMAIN PRIMES")
        print("="*50)
        
        prime_set = set(self.primes)
        sophie_germain = []
        
        for p in self.primes:
            if 2*p + 1 in prime_set:
                sophie_germain.append(p)
        
        print(f"Found {len(sophie_germain)} Sophie Germain primes up to {self.limit}")
        print(f"First 20: {sophie_germain[:20]}")
        
        # Density analysis
        density = len(sophie_germain) / len(self.primes)
        print(f"Density among all primes: {density:.3%}")
        
        return sophie_germain
    
    def palindromic_primes(self):
        """Find palindromic primes."""
        print("\n" + "="*50)
        print("PALINDROMIC PRIMES")
        print("="*50)
        
        palindromes = []
        for p in self.primes:
            s = str(p)
            if s == s[::-1]:
                palindromes.append(p)
        
        print(f"Found {len(palindromes)} palindromic primes")
        print(f"Examples: {palindromes[:20]}")
        
        return palindromes
    
    def prime_constellations(self):
        """Find prime constellations (specific patterns)."""
        print("\n" + "="*50)
        print("PRIME CONSTELLATIONS")
        print("="*50)
        
        prime_set = set(self.primes)
        
        # Prime triplets (p, p+2, p+6) or (p, p+4, p+6)
        triplets_2_6 = []
        triplets_4_6 = []
        
        for p in self.primes:
            if p+2 in prime_set and p+6 in prime_set:
                triplets_2_6.append((p, p+2, p+6))
            if p+4 in prime_set and p+6 in prime_set:
                triplets_4_6.append((p, p+4, p+6))
        
        print(f"Prime triplets (p, p+2, p+6): {len(triplets_2_6)}")
        print(f"  Examples: {triplets_2_6[:5]}")
        
        print(f"Prime triplets (p, p+4, p+6): {len(triplets_4_6)}")
        print(f"  Examples: {triplets_4_6[:5]}")
        
        # Cousin primes (differ by 4)
        cousins = []
        for p in self.primes:
            if p+4 in prime_set:
                cousins.append((p, p+4))
        
        print(f"Cousin primes (p, p+4): {len(cousins)}")
        print(f"  Examples: {cousins[:5]}")
        
        # Sexy primes (differ by 6)
        sexy = []
        for p in self.primes:
            if p+6 in prime_set:
                sexy.append((p, p+6))
        
        print(f"Sexy primes (p, p+6): {len(sexy)}")
        print(f"  Examples: {sexy[:5]}")
        
        return triplets_2_6, triplets_4_6, cousins, sexy
    
    def visualize_patterns(self):
        """Create visualizations of discovered patterns."""
        plt.figure(figsize=(15, 10))
        
        # Subplot 1: Gap distribution
        plt.subplot(2, 3, 1)
        gaps = pf.prime_gaps(min(self.limit, 1000))
        plt.hist(gaps, bins=20, edgecolor='black', alpha=0.7)
        plt.xlabel('Gap size')
        plt.ylabel('Frequency')
        plt.title('Prime Gap Distribution')
        
        # Subplot 2: Primes on spiral
        plt.subplot(2, 3, 2)
        coords = pf.ulam_spiral_coordinates(min(self.limit, 400))
        prime_set = set(self.primes)
        for x, y, n in coords:
            if n in prime_set:
                plt.plot(x, y, 'r.', markersize=3)
            else:
                plt.plot(x, y, 'k.', markersize=0.5, alpha=0.2)
        plt.title('Ulam Spiral')
        plt.axis('equal')
        
        # Subplot 3: Modulo patterns
        plt.subplot(2, 3, 3)
        mod_6 = [p % 6 for p in self.primes[:500]]
        plt.hist(mod_6, bins=6, edgecolor='black', alpha=0.7)
        plt.xlabel('Prime mod 6')
        plt.ylabel('Count')
        plt.title('Primes Modulo 6')
        
        # Subplot 4: Prime density
        plt.subplot(2, 3, 4)
        windows = []
        densities = []
        window_size = 100
        for start in range(0, min(self.limit, 5000), window_size):
            count = sum(1 for p in self.primes if start <= p < start + window_size)
            windows.append(start + window_size/2)
            densities.append(count / window_size)
        plt.plot(windows, densities, 'b-', linewidth=1)
        theoretical = [1/np.log(x) for x in windows]
        plt.plot(windows, theoretical, 'r--', alpha=0.7, label='1/ln(x)')
        plt.xlabel('x')
        plt.ylabel('Density')
        plt.title('Local Prime Density')
        plt.legend()
        
        # Subplot 5: Consecutive gaps
        plt.subplot(2, 3, 5)
        gaps = pf.prime_gaps(min(self.limit, 1000))
        if len(gaps) > 1:
            plt.scatter(gaps[:-1], gaps[1:], alpha=0.5, s=10)
            plt.xlabel('Gap n')
            plt.ylabel('Gap n+1')
            plt.title('Consecutive Prime Gaps')
        
        # Subplot 6: Twin prime distribution
        plt.subplot(2, 3, 6)
        twins = pf.twin_primes(min(self.limit, 5000))
        twin_positions = [t[0] for t in twins]
        plt.scatter(range(len(twin_positions)), twin_positions, s=2)
        plt.xlabel('Twin pair index')
        plt.ylabel('Position')
        plt.title('Twin Prime Positions')
        
        plt.suptitle('Prime Number Patterns', fontsize=14, fontweight='bold')
        plt.tight_layout()
        
        import os
        os.makedirs('results', exist_ok=True)
        plt.savefig('results/prime_patterns.png', dpi=100, bbox_inches='tight')
        print("\n✓ Visualization saved to results/prime_patterns.png")

if __name__ == "__main__":
    print("🔍 PRIME PATTERN FINDER")
    print("="*60)
    
    # Initialize with primes up to 10000
    finder = PatternFinder(10000)
    
    # Run all pattern analyses
    finder.digit_patterns()
    finder.gap_patterns()
    finder.arithmetic_progressions()
    finder.modular_patterns()
    finder.sophie_germain_primes()
    finder.palindromic_primes()
    finder.prime_constellations()
    
    # Create visualizations
    finder.visualize_patterns()
    
    print("\n" + "="*60)
    print("PATTERN SUMMARY:")
    print("-"*60)
    print("✓ Primes avoid certain last digits (0, 2, 4, 5, 6, 8)")
    print("✓ Gaps of 2 and 6 are most common")
    print("✓ Many arithmetic progressions exist")
    print("✓ Primes cluster in certain modular classes")
    print("✓ Special prime types (Sophie Germain, palindromic) are rare")
    print("✓ Prime constellations follow predictable patterns")
    print("\n💡 The primes have structure hidden in apparent randomness!")