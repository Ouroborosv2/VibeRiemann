#!/usr/bin/env python3
"""
Prime Number Exploration Framework
Interactive exploration of prime distribution from fundamentals to Riemann Hypothesis
"""

import sys
import os
import math
import time
import numpy as np
from typing import List, Dict, Tuple

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.fundamentals import PrimeFundamentals
from core.counting import PrimeCounter, PrimeDensityAnalyzer
from core.approximations import PrimeApproximations, HistoricalContext

class PrimeExplorer:
    """Main interface for exploring prime numbers."""
    
    def __init__(self):
        print("Initializing Prime Explorer...")
        self.pf = PrimeFundamentals()
        self.counter = PrimeCounter()
        self.approx = PrimeApproximations()
        self.analyzer = PrimeDensityAnalyzer()
        self.context = HistoricalContext()
        print("Ready!\n")
    
    def section_4_fundamentals(self):
        """Section 4: The Bedrock - Fundamental Concepts"""
        print("=" * 60)
        print("SECTION 4: THE BEDROCK - FUNDAMENTAL CONCEPTS")
        print("=" * 60)
        
        # 1. Sieve of Eratosthenes
        print("\n1. SIEVE OF ERATOSTHENES")
        print("-" * 40)
        print("The ancient algorithm for finding all primes up to n.")
        
        limit = 1000
        start = time.time()
        primes = self.pf.sieve_of_eratosthenes(limit)
        elapsed = time.time() - start
        
        print(f"Found {len(primes)} primes up to {limit} in {elapsed:.4f} seconds")
        print(f"First 20 primes: {primes[:20]}")
        print(f"Last 10 primes: {primes[-10:]}")
        
        # 2. Euclid's Infinity Proof
        print("\n2. EUCLID'S INFINITY PROOF")
        print("-" * 40)
        print("Demonstrating that there are infinitely many primes.")
        
        test_primes = [2, 3, 5, 7, 11]
        print(f"\nStarting with primes: {test_primes}")
        euclid_num, new_primes = self.pf.euclids_proof_demonstration(test_primes)
        
        # 3. Prime Gaps
        print("\n3. PRIME GAPS ANALYSIS")
        print("-" * 40)
        gaps = self.pf.prime_gaps(1000)
        print(f"Statistics for gaps between primes up to 1000:")
        print(f"  Average gap: {np.mean(gaps):.2f}")
        print(f"  Maximum gap: {max(gaps)}")
        print(f"  Minimum gap: {min(gaps)}")
        print(f"  Unique gap sizes: {len(set(gaps))}")
        
        # 4. Twin Primes
        print("\n4. TWIN PRIMES")
        print("-" * 40)
        twins = self.pf.twin_primes(500)
        print(f"Found {len(twins)} twin prime pairs up to 500")
        print(f"First 10 pairs: {twins[:10]}")
        
        return primes
    
    def section_3_early_approximations(self):
        """Section 3: Early Attempts - Historical Approximations"""
        print("\n" + "=" * 60)
        print("SECTION 3: EARLY ATTEMPTS - HISTORICAL APPROXIMATIONS")
        print("=" * 60)
        
        # Historical context
        print("\nHISTORICAL TIMELINE:")
        print("-" * 40)
        for year, person, event in self.context.timeline()[:3]:
            print(f"{year}: {person}")
            print(f"  {event}")
        
        # Compare approximations
        print("\nCOMPARING EARLY APPROXIMATIONS:")
        print("-" * 40)
        
        test_values = [100, 1000, 10000, 100000, 1000000]
        
        print(f"{'x':<10} {'π(x)':<10} {'x/ln(x)':<12} {'Legendre':<12} {'Li(x)':<12}")
        print("-" * 58)
        
        for x in test_values:
            if x <= 100000:  # Use exact count for smaller values
                actual = self.counter.prime_pi(x)
            else:
                actual = 78498  # Known value for 1,000,000
            
            naive = self.approx.naive_approximation(x)
            legendre = self.approx.legendre_approximation(x)
            li = self.approx.logarithmic_integral(x)
            
            print(f"{x:<10,} {actual:<10,} {naive:<12.1f} {legendre:<12.1f} {li:<12.1f}")
        
        # Show Gauss's insight
        print("\nGAUSS'S INSIGHT (Age 15):")
        print("-" * 40)
        print(self.context.gauss_story()[:400] + "...")
        
        # Error analysis
        print("\nERROR ANALYSIS:")
        print("-" * 40)
        x = 10000
        actual = self.counter.prime_pi(x)
        comparisons = self.approx.compare_approximations(x, actual)
        
        print(f"For x = {x:,} (actual π(x) = {actual:,}):")
        for name, data in sorted(comparisons.items(), 
                                 key=lambda x: abs(x[1]['error'])):
            error = data['error']
            pct = data['percent_error']
            print(f"  {name:<15}: error = {error:+6.1f} ({pct:5.2f}%)")
    
    def section_2_prime_number_theorem(self):
        """Section 2: The Best Approximation - Prime Number Theorem"""
        print("\n" + "=" * 60)
        print("SECTION 2: THE BEST APPROXIMATION - PRIME NUMBER THEOREM")
        print("=" * 60)
        
        print("\nTHE PRIME NUMBER THEOREM:")
        print("-" * 40)
        print("π(x) ~ x/ln(x) as x → ∞")
        print("Better: π(x) ~ Li(x) = ∫[2,x] 1/ln(t) dt")
        
        # Demonstrate convergence
        print("\nCONVERGENCE TO ASYMPTOTIC BEHAVIOR:")
        print("-" * 40)
        
        powers = range(2, 8)
        print(f"{'10^k':<8} {'π(10^k)':<12} {'10^k/ln(10^k)':<15} {'Li(10^k)':<15} {'Li error':<10}")
        print("-" * 65)
        
        for k in powers:
            x = 10 ** k
            if k <= 6:
                actual = self.counter.prime_pi(x)
            else:
                # Known values for larger x
                actual = {7: 664579, 8: 5761455, 9: 50847534}.get(k, 0)
            
            naive = x / math.log(x)
            li = self.approx.logarithmic_integral(x)
            li_error = (li - actual) / actual * 100 if actual > 0 else 0
            
            print(f"10^{k:<5} {actual:<12,} {naive:<15,.1f} {li:<15,.1f} {li_error:+9.3f}%")
        
        # Demonstrate oscillation of error
        print("\nERROR OSCILLATION:")
        print("-" * 40)
        print("The error Li(x) - π(x) oscillates around 0.")
        print("The Riemann Hypothesis describes these oscillations precisely.")
        
        # Calculate errors for range
        x_values = [1000 * i for i in range(1, 11)]
        errors = []
        for x in x_values:
            actual = self.counter.prime_pi(x)
            li = self.approx.logarithmic_integral(x)
            errors.append(li - actual)
        
        print(f"\nErrors for x = 1000, 2000, ..., 10000:")
        print(f"  {errors}")
        print(f"  Note the changes in sign!")
        
        # Prime races
        print("\nPRIME RACES (Dirichlet's Theorem):")
        print("-" * 40)
        races = self.counter.prime_races(10000, mod=4)
        
        # Bertrand's Postulate
        print("\nBERTRAND'S POSTULATE:")
        print("-" * 40)
        print("For n > 1, there's always a prime between n and 2n.")
        
        for n in [10, 100, 1000]:
            valid, primes = self.counter.bertrand_postulate_verification(n)
            print(f"n = {n}: Found {len(primes)} primes between {n} and {2*n}")
    
    def section_1_riemann_hypothesis(self):
        """Section 1: The Summit - The Riemann Hypothesis"""
        print("\n" + "=" * 60)
        print("SECTION 1: THE SUMMIT - THE RIEMANN HYPOTHESIS")
        print("=" * 60)
        
        print("\nTHE RIEMANN HYPOTHESIS (1859):")
        print("-" * 40)
        print("All non-trivial zeros of the Riemann zeta function")
        print("ζ(s) = Σ(1/n^s) lie on the critical line Re(s) = 1/2")
        
        print("\nWHY IT MATTERS:")
        print("-" * 40)
        print("1. It gives the best possible error bound for Li(x)")
        print("2. Error term: |π(x) - Li(x)| = O(√x * ln(x))")
        print("3. Implies optimal randomness in prime distribution")
        
        print("\nRIEMANN'S R FUNCTION:")
        print("-" * 40)
        print("An even better approximation using Möbius function:")
        
        test_x = [1000, 10000, 100000]
        print(f"{'x':<10} {'π(x)':<10} {'Li(x)':<12} {'R(x)':<12}")
        print("-" * 44)
        
        for x in test_x:
            actual = self.counter.prime_pi(x)
            li = self.approx.logarithmic_integral(x)
            r = self.approx.riemann_r_function(x)
            
            print(f"{x:<10,} {actual:<10,} {li:<12.1f} {r:<12.1f}")
        
        print("\nCONNECTION TO ZEROS:")
        print("-" * 40)
        print("The error term oscillates based on the zeros of ζ(s).")
        print("First few non-trivial zeros (imaginary parts):")
        print("  14.134725, 21.022040, 25.010856, 30.424878, ...")
        print("\nEach zero contributes an oscillating term to the error.")
        
        print("\nCURRENT STATUS:")
        print("-" * 40)
        print("• Over 10^13 zeros verified to lie on critical line")
        print("• $1 million Clay Mathematics Institute prize")
        print("• Connected to quantum physics and random matrices")
        print("• Would prove many other conjectures if true")
    
    def interactive_exploration(self):
        """Interactive exploration mode."""
        print("\n" + "=" * 60)
        print("INTERACTIVE EXPLORATION")
        print("=" * 60)
        
        while True:
            print("\nChoose an exploration:")
            print("1. Calculate π(x) for custom value")
            print("2. Compare approximations at a point")
            print("3. Find nth prime")
            print("4. Analyze prime gaps in range")
            print("5. Test primality of a number")
            print("6. Generate prime table")
            print("7. Exit interactive mode")
            
            choice = input("\nEnter choice (1-7): ").strip()
            
            if choice == '1':
                x = int(input("Enter x: "))
                actual = self.counter.prime_pi(x)
                li = self.approx.logarithmic_integral(x)
                simple = x / math.log(x) if x > 1 else 0
                print(f"\nπ({x:,}) = {actual:,}")
                print(f"Li({x:,}) ≈ {li:.1f} (error: {li-actual:+.1f})")
                print(f"x/ln(x) ≈ {simple:.1f} (error: {simple-actual:+.1f})")
                
            elif choice == '2':
                x = float(input("Enter x: "))
                actual = self.counter.prime_pi(int(x))
                comparisons = self.approx.compare_approximations(x, actual)
                print(f"\nApproximations for x = {x:,}:")
                for name, data in comparisons.items():
                    print(f"  {name}: {data['value']:.2f}")
                
            elif choice == '3':
                n = int(input("Enter n (for nth prime): "))
                prime = self.counter.nth_prime(n)
                print(f"\nThe {n}th prime is {prime:,}")
                
            elif choice == '4':
                start = int(input("Enter start: "))
                end = int(input("Enter end: "))
                primes = self.pf.segmented_sieve(start, end)
                if len(primes) > 1:
                    gaps = [primes[i+1] - primes[i] for i in range(len(primes)-1)]
                    print(f"\nFound {len(primes)} primes in [{start}, {end}]")
                    print(f"Average gap: {np.mean(gaps):.2f}")
                    print(f"Max gap: {max(gaps)}")
                
            elif choice == '5':
                n = int(input("Enter number to test: "))
                is_prime = self.pf.is_prime(n)
                print(f"\n{n} is {'prime' if is_prime else 'composite'}")
                if not is_prime and n > 1:
                    factors = self.pf.prime_factorization(n)
                    print(f"Prime factorization: {factors}")
                
            elif choice == '6':
                limit = int(input("Generate primes up to: "))
                primes = self.pf.sieve_of_eratosthenes(limit)
                print(f"\nGenerated {len(primes)} primes")
                show = input("Show all? (y/n): ").lower() == 'y'
                if show:
                    for i in range(0, len(primes), 10):
                        print(primes[i:i+10])
                
            elif choice == '7':
                break
            
            else:
                print("Invalid choice. Please try again.")
    
    def run_complete_journey(self):
        """Run the complete journey from fundamentals to Riemann Hypothesis."""
        print("\n" + "=" * 70)
        print(" JOURNEY TO THE RIEMANN HYPOTHESIS ".center(70))
        print(" A Computational Exploration of Prime Numbers ".center(70))
        print("=" * 70)
        
        input("\nPress Enter to begin with Section 4: Fundamentals...")
        self.section_4_fundamentals()
        
        input("\nPress Enter to continue to Section 3: Early Approximations...")
        self.section_3_early_approximations()
        
        input("\nPress Enter to continue to Section 2: Prime Number Theorem...")
        self.section_2_prime_number_theorem()
        
        input("\nPress Enter to reach Section 1: The Riemann Hypothesis...")
        self.section_1_riemann_hypothesis()
        
        print("\n" + "=" * 70)
        print(" JOURNEY COMPLETE ".center(70))
        print("=" * 70)
        
        print("\nYou've traveled from the ancient Sieve of Eratosthenes")
        print("through Gauss's teenage insights, to the Prime Number Theorem,")
        print("and finally to the greatest unsolved problem in mathematics.")
        
        explore = input("\nWould you like to explore interactively? (y/n): ")
        if explore.lower() == 'y':
            self.interactive_exploration()


def main():
    """Main entry point."""
    explorer = PrimeExplorer()
    
    print("\nWelcome to the Prime Number Explorer!")
    print("\nOptions:")
    print("1. Run complete journey (recommended for first time)")
    print("2. Jump to interactive exploration")
    print("3. Run specific section")
    
    choice = input("\nEnter choice (1-3): ").strip()
    
    if choice == '1':
        explorer.run_complete_journey()
    elif choice == '2':
        explorer.interactive_exploration()
    elif choice == '3':
        print("\nSections:")
        print("4. Fundamentals (Sieve, Euclid)")
        print("3. Early Approximations (Gauss, Legendre)")
        print("2. Prime Number Theorem")
        print("1. Riemann Hypothesis")
        
        section = input("Enter section (1-4): ").strip()
        
        if section == '4':
            explorer.section_4_fundamentals()
        elif section == '3':
            explorer.section_3_early_approximations()
        elif section == '2':
            explorer.section_2_prime_number_theorem()
        elif section == '1':
            explorer.section_1_riemann_hypothesis()
        
        explore = input("\nContinue to interactive exploration? (y/n): ")
        if explore.lower() == 'y':
            explorer.interactive_exploration()
    
    print("\nThank you for exploring the world of prime numbers!")


if __name__ == "__main__":
    main()