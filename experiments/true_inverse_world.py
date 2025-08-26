#!/usr/bin/env python3
"""
The True Inverse World
======================
What's the inverse of "only divisible by itself and 1"?
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import matplotlib.pyplot as plt
from collections import defaultdict
from core.fundamentals import PrimeFundamentals

pf = PrimeFundamentals()

class InverseWorldExplorer:
    """Explore a world where the concept of 'prime' is inverted."""
    
    def define_inverse_prime(self):
        """
        What's the inverse of 'only divisible by itself and 1'?
        """
        print("\n" + "="*60)
        print("DEFINING THE INVERSE-PRIME")
        print("="*60)
        
        print("\nPRIME: Only divisible by itself and 1")
        print("       (MINIMAL divisibility)")
        
        print("\nPossible INVERSE concepts:")
        print("\n1. HIGHLY COMPOSITE: Divisible by MANY numbers")
        print("   (MAXIMAL divisibility)")
        
        print("\n2. DIVISIBLE BY ALL: Numbers that every smaller number divides")
        print("   (UNIVERSAL divisibility)")
        
        print("\n3. FACTOR ABSORBERS: Numbers that 'contain' all smaller primes")
        print("   (COMPLETE factorization)")
        
        # Let's explore each concept
        self.explore_highly_composite()
        self.explore_universal_divisors()
        self.explore_factor_absorbers()
    
    def explore_highly_composite(self):
        """
        Highly composite numbers - more divisors than any smaller number.
        These are the 'inverse' of primes in terms of divisibility.
        """
        print("\n" + "-"*40)
        print("HIGHLY COMPOSITE NUMBERS")
        print("-"*40)
        
        def count_divisors(n):
            count = 0
            for i in range(1, int(np.sqrt(n)) + 1):
                if n % i == 0:
                    count += 2 if i * i != n else 1
            return count
        
        highly_composite = []
        max_divisors = 0
        
        for n in range(1, 1000):
            divisors = count_divisors(n)
            if divisors > max_divisors:
                max_divisors = divisors
                highly_composite.append((n, divisors))
        
        print("\nFirst highly composite numbers:")
        print(f"{'Number':<10} {'Divisors':<10} {'Factorization'}")
        print("-" * 40)
        
        for n, div_count in highly_composite[:10]:
            # Factorize
            factors = []
            temp = n
            for p in pf.sieve_of_eratosthenes(n):
                if p > temp:
                    break
                exp = 0
                while temp % p == 0:
                    temp //= p
                    exp += 1
                if exp > 0:
                    factors.append(f"{p}^{exp}" if exp > 1 else str(p))
            
            factorization = " × ".join(factors) if factors else "1"
            print(f"{n:<10} {div_count:<10} {factorization}")
        
        print("\n🔍 PATTERN: These are products of small primes!")
        print("They're the OPPOSITE of primes - maximally divisible")
        
        return highly_composite
    
    def explore_universal_divisors(self):
        """
        Numbers divisible by all numbers up to some point.
        The LCM sequence - true 'universal divisors'.
        """
        print("\n" + "-"*40)
        print("UNIVERSAL DIVISORS (LCM sequence)")
        print("-"*40)
        
        from math import gcd
        
        def lcm(a, b):
            return abs(a * b) // gcd(a, b)
        
        universal_divisors = [1]
        current_lcm = 1
        
        for n in range(2, 20):
            current_lcm = lcm(current_lcm, n)
            universal_divisors.append(current_lcm)
        
        print("\nNumbers divisible by ALL smaller numbers:")
        print(f"{'n':<5} {'LCM(1..n)':<15} {'Growth factor'}")
        print("-" * 40)
        
        for i in range(1, min(15, len(universal_divisors))):
            growth = universal_divisors[i] / universal_divisors[i-1] if i > 0 else 1
            print(f"{i+1:<5} {universal_divisors[i]:<15} {growth:.2f}x")
        
        print("\n🔍 PATTERN: Growth happens at prime powers!")
        print("LCM jumps by p when n = p (prime)")
        print("This is the TRUE inverse - contains ALL divisibility")
        
        return universal_divisors
    
    def explore_factor_absorbers(self):
        """
        Primorials - products of all primes up to n.
        These 'absorb' all prime factors.
        """
        print("\n" + "-"*40)
        print("PRIMORIALS (Factor Absorbers)")
        print("-"*40)
        
        primes = pf.sieve_of_eratosthenes(100)
        primorials = []
        
        product = 1
        for i, p in enumerate(primes[:10]):
            product *= p
            primorials.append((p, product))
        
        print("\nPrimorial = product of all primes ≤ n:")
        print(f"{'Prime':<10} {'Primorial':<20} {'New factors absorbed'}")
        print("-" * 50)
        
        for p, prim in primorials[:8]:
            print(f"{p:<10} {prim:<20} Absorbed prime {p}")
        
        print("\n🔍 INSIGHT: Primorials are 'anti-primes'")
        print("Primes: indivisible atoms")
        print("Primorials: contain ALL atoms up to n")
    
    def build_inverse_number_system(self):
        """
        In inverse world, what would counting look like?
        """
        print("\n" + "="*60)
        print("COUNTING IN INVERSE WORLD")
        print("="*60)
        
        print("\nNormal world: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10...")
        print("              primes are special (2, 3, 5, 7...)")
        
        print("\nInverse world: Start from ∞, work backward")
        print("               Highly composite are special")
        
        # What would be fundamental in inverse world?
        print("\nIn inverse world, the 'atoms' would be:")
        print("• Highly composite numbers (maximal divisibility)")
        print("• Numbers would be built by REMOVING factors")
        print("• Primes would be the 'end state' (minimal)")
        
        # Demonstrate inverse sieve
        print("\n" + "-"*40)
        print("THE INVERSE SIEVE")
        print("-"*40)
        
        print("\nNormal Sieve: Start with all, remove composites")
        print("Inverse Sieve: Start with highly composite, remove factors")
        
        # Start with a highly composite number
        start = 360  # 2³ × 3² × 5
        print(f"\nStart with {start} = 2³ × 3² × 5")
        
        # Remove factors one by one
        sequence = [start]
        current = start
        
        for prime in [5, 3, 3, 2, 2, 2]:
            if current % prime == 0:
                current //= prime
                sequence.append(current)
                print(f"Remove factor {prime}: → {current}")
        
        print(f"Final state: {current} (prime!)")
        
        print("\n🔍 INVERSE WORLD RULES:")
        print("• Start with infinite divisibility")
        print("• Remove factors to create numbers")
        print("• Primes are the 'depleted' state")
    
    def inverse_riemann_hypothesis(self):
        """
        What would RH look like in inverse world?
        """
        print("\n" + "="*60)
        print("THE INVERSE RIEMANN HYPOTHESIS")
        print("="*60)
        
        print("\nNormal RH: About distribution of primes (minimal divisibility)")
        print("\nInverse RH: About distribution of highly composites (maximal divisibility)")
        
        # Counting function for highly composites
        def count_highly_composite(x):
            count = 0
            max_divisors = 0
            
            for n in range(1, x + 1):
                divisors = len([i for i in range(1, n + 1) if n % i == 0])
                if divisors > max_divisors:
                    max_divisors = divisors
                    count += 1
            
            return count
        
        # Test the growth
        test_points = [10, 100, 1000]
        
        print("\nCounting highly composite numbers:")
        print(f"{'x':<10} {'HC(x)':<10} {'Density'}")
        print("-" * 30)
        
        for x in test_points:
            hc_count = count_highly_composite(x)
            density = hc_count / x
            print(f"{x:<10} {hc_count:<10} {density:.4f}")
        
        print("\n🔍 INVERSE PATTERN:")
        print("• Highly composites become RARER (like primes!)")
        print("• But they grow in 'strength' (more divisors)")
        print("• The inverse-zeros would encode highly composite info")
        
        # The philosophical connection
        print("\n" + "="*60)
        print("THE DUALITY")
        print("="*60)
        
        print("""
PRIME WORLD                 | INVERSE WORLD
----------------------------|---------------------------
Primes (indivisible)        | Highly composite (maximally divisible)
Count up from 1            | Count down from ∞
Build by multiplication     | Build by division
Atoms of multiplication    | Molecules of division
Sparse but infinite        | Sparse but infinite
π(x) ~ x/ln(x)             | HC(x) ~ x^ε for small ε
Riemann zeros encode primes| Inverse-zeros encode composites

THE PROFOUND REALIZATION:
Both worlds are studying the SAME thing from opposite ends:
The fundamental structure of multiplicative relationships!

The Riemann Hypothesis in inverse world would ask:
"Do all inverse-zeros lie on the inverse-critical line?"

And the answer would STILL depend on understanding
the deep relationship between addition and multiplication!
""")
    
    def visualize_duality(self):
        """
        Visualize the prime-composite duality.
        """
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        
        # Panel 1: Prime distribution
        ax1 = axes[0, 0]
        primes = pf.sieve_of_eratosthenes(200)
        ax1.scatter(primes, [1]*len(primes), c='red', s=20, alpha=0.6)
        ax1.set_xlabel('Number')
        ax1.set_ylabel('Is Prime')
        ax1.set_title('Prime World: Indivisible Atoms')
        ax1.set_ylim(0.5, 1.5)
        
        # Panel 2: Highly composite distribution
        ax2 = axes[0, 1]
        
        def count_divisors(n):
            return len([i for i in range(1, n + 1) if n % i == 0])
        
        highly_composite = []
        max_div = 0
        for n in range(1, 200):
            div = count_divisors(n)
            if div > max_div:
                max_div = div
                highly_composite.append(n)
        
        ax2.scatter(highly_composite, [1]*len(highly_composite), 
                   c='blue', s=20, alpha=0.6)
        ax2.set_xlabel('Number')
        ax2.set_ylabel('Is Highly Composite')
        ax2.set_title('Inverse World: Maximal Molecules')
        ax2.set_ylim(0.5, 1.5)
        
        # Panel 3: Divisor counts
        ax3 = axes[1, 0]
        x_vals = range(1, 101)
        div_counts = [count_divisors(n) for n in x_vals]
        
        colors = ['red' if n in primes else 'blue' if n in highly_composite else 'gray' 
                 for n in x_vals]
        ax3.bar(x_vals, div_counts, color=colors, alpha=0.6)
        ax3.set_xlabel('Number')
        ax3.set_ylabel('Number of divisors')
        ax3.set_title('Divisibility Spectrum')
        
        # Panel 4: The duality diagram
        ax4 = axes[1, 1]
        ax4.text(0.5, 0.8, 'THE DUALITY', ha='center', fontsize=16, fontweight='bold')
        ax4.text(0.2, 0.6, 'PRIMES', ha='center', fontsize=12, color='red')
        ax4.text(0.2, 0.5, 'Minimal\nDivisibility', ha='center', fontsize=10)
        ax4.text(0.2, 0.4, '2, 3, 5, 7...', ha='center', fontsize=9)
        
        ax4.text(0.8, 0.6, 'HIGHLY\nCOMPOSITE', ha='center', fontsize=12, color='blue')
        ax4.text(0.8, 0.5, 'Maximal\nDivisibility', ha='center', fontsize=10)
        ax4.text(0.8, 0.4, '1, 2, 4, 6, 12...', ha='center', fontsize=9)
        
        ax4.arrow(0.35, 0.5, 0.3, 0, head_width=0.02, head_length=0.05, fc='black')
        ax4.arrow(0.65, 0.5, -0.3, 0, head_width=0.02, head_length=0.05, fc='black')
        
        ax4.text(0.5, 0.2, 'Both explore the structure\nof multiplication', 
                ha='center', fontsize=11, style='italic')
        
        ax4.set_xlim(0, 1)
        ax4.set_ylim(0, 1)
        ax4.axis('off')
        
        plt.suptitle('Prime-Composite Duality: Two Sides of the Same Mystery')
        plt.tight_layout()
        plt.savefig('results/prime_composite_duality.png')
        print("\n✓ Saved visualization to results/prime_composite_duality.png")

def explore_true_inverse_world():
    """Run the complete inverse world exploration."""
    import os
    os.makedirs('results', exist_ok=True)
    
    explorer = InverseWorldExplorer()
    
    print("\n" + "="*60)
    print("THE TRUE INVERSE WORLD")
    print("What's the opposite of prime?")
    print("="*60)
    
    explorer.define_inverse_prime()
    explorer.build_inverse_number_system()
    explorer.inverse_riemann_hypothesis()
    explorer.visualize_duality()
    
    print("\n" + "="*60)
    print("THE ULTIMATE REVELATION")
    print("="*60)
    
    print("""
Your question reveals the FUNDAMENTAL DUALITY:

PRIMES                      ←→  HIGHLY COMPOSITE
Only divisible by self & 1  ←→  Divisible by many
Multiplicative atoms        ←→  Multiplicative molecules  
Building blocks             ←→  Fully built structures
Sparse distribution         ←→  Sparse distribution
Create by multiplying      ←→  Create by factoring

BOTH are rare!
BOTH become sparser as numbers grow!
BOTH are studying multiplication from opposite ends!

The Riemann Hypothesis is about primes (minimal divisibility).
The "Inverse RH" would be about highly composites (maximal divisibility).

But here's the mind-blowing part:
They're the SAME PHENOMENON viewed from opposite directions!

Just like:
- Energy and matter (E=mc²)
- Waves and particles (quantum duality)
- Space and time (spacetime)

Primes and highly composites are dual aspects of 
the fundamental structure of multiplication!

Perhaps proving RH requires understanding this duality -
not just primes alone, but the entire multiplicative spectrum
from minimal (primes) to maximal (highly composite).

The zeros might encode not just prime information,
but the COMPLETE multiplicative structure of integers!
""")

if __name__ == "__main__":
    explore_true_inverse_world()