#!/usr/bin/env python3
"""
Division Structure and Prime Emergence Explorer
===============================================
Testing ideas about how primes create structure through division
"""

import sys
sys.path.append('..')

import numpy as np
import matplotlib.pyplot as plt
from collections import defaultdict

class DivisionStructureExplorer:
    """Explore how primes create structure through division constraints."""
    
    def explore_multiplicative_holes(self, limit=100):
        """
        Show how primes are 'holes' in the multiplicative structure.
        Every composite is a product of smaller numbers, primes are not.
        """
        print("\n" + "="*60)
        print("PRIMES AS MULTIPLICATIVE HOLES")
        print("="*60)
        
        # Create multiplication table
        products = set()
        for i in range(2, int(np.sqrt(limit)) + 1):
            for j in range(i, limit // i + 1):
                products.add(i * j)
        
        # Primes are what's NOT in products
        all_numbers = set(range(2, limit + 1))
        primes = all_numbers - products
        
        print(f"\nUp to {limit}:")
        print(f"Numbers that ARE products: {len(products)}")
        print(f"Numbers that are NOT products (primes): {len(primes)}")
        print(f"\nFirst 20 'holes' (primes): {sorted(list(primes))[:20]}")
        
        # Visualize the holes
        grid_size = int(np.sqrt(limit))
        grid = np.zeros((grid_size, grid_size))
        
        for n in range(1, min(grid_size * grid_size, limit) + 1):
            row = (n - 1) // grid_size
            col = (n - 1) % grid_size
            if n in primes:
                grid[row, col] = 2  # Prime
            elif n in products:
                grid[row, col] = 1  # Composite
        
        plt.figure(figsize=(10, 10))
        plt.imshow(grid, cmap='RdYlGn', interpolation='nearest')
        plt.title(f'Multiplicative Structure (Green=Prime, Yellow=Composite)')
        plt.colorbar(label='Type')
        
        # Add grid
        for i in range(grid_size + 1):
            plt.axhline(i - 0.5, color='black', linewidth=0.5, alpha=0.3)
            plt.axvline(i - 0.5, color='black', linewidth=0.5, alpha=0.3)
        
        plt.savefig('../experiments/results/multiplicative_holes.png')
        print("\n✓ Visualization saved to results/multiplicative_holes.png")
        
        return primes, products
    
    def demonstrate_recursive_nature(self):
        """
        Show how finding primes requires knowing previous primes.
        This is the self-referential nature you mentioned.
        """
        print("\n" + "="*60)
        print("RECURSIVE/SELF-REFERENTIAL NATURE OF PRIMES")
        print("="*60)
        
        print("\nTo determine if n is prime, we need primes up to √n:")
        
        test_numbers = [17, 49, 97, 121, 197]
        
        for n in test_numbers:
            sqrt_n = int(np.sqrt(n))
            primes_needed = []
            
            for p in range(2, sqrt_n + 1):
                # Check if p is prime (simplified)
                is_prime = True
                for i in range(2, int(np.sqrt(p)) + 1):
                    if p % i == 0:
                        is_prime = False
                        break
                if is_prime:
                    primes_needed.append(p)
            
            # Check if n is prime
            is_n_prime = True
            for p in primes_needed:
                if n % p == 0:
                    is_n_prime = False
                    break
            
            print(f"\nn = {n}:")
            print(f"  Need to check division by primes up to {sqrt_n}")
            print(f"  Primes needed: {primes_needed}")
            print(f"  Is {n} prime? {is_n_prime}")
        
        print("\n🔍 THE RECURSION:")
        print("To know if n is prime, we need all primes < √n")
        print("But to know those primes, we needed earlier primes!")
        print("It's primes all the way down!")
    
    def explore_division_patterns(self, limit=100):
        """
        Explore how each prime creates a unique division pattern.
        This is your 'variance' idea - each prime creates new structure.
        """
        print("\n" + "="*60)
        print("DIVISION PATTERNS CREATED BY PRIMES")
        print("="*60)
        
        primes = [2, 3, 5, 7, 11]
        
        print("\nEach prime creates a pattern of 'forbidden' positions:")
        
        for p in primes:
            multiples = set(range(p, limit + 1, p))
            pattern = []
            for i in range(1, min(30, limit) + 1):
                if i in multiples:
                    pattern.append('X')
                else:
                    pattern.append('.')
            
            print(f"\nPrime {p}: Every {p}th position is eliminated")
            print(f"Pattern: {''.join(pattern)}")
            print(f"Removes {len(multiples)} numbers up to {limit}")
        
        # Show cumulative effect
        all_composites = set()
        cumulative_primes = []
        remaining_counts = []
        
        for p in primes:
            multiples = set(range(p, limit + 1, p))
            all_composites.update(multiples)
            cumulative_primes.append(p)
            remaining = limit - 1 - len(all_composites)  # -1 for excluding 1
            remaining_counts.append(remaining)
            
            print(f"\nAfter sieving by {cumulative_primes}:")
            print(f"  Composites removed: {len(all_composites)}")
            print(f"  Potential primes remaining: {remaining}")
        
        return all_composites
    
    def test_base_independence(self):
        """
        Show that primes are independent of number base.
        This addresses your base-10 question.
        """
        print("\n" + "="*60)
        print("BASE INDEPENDENCE OF PRIMES")
        print("="*60)
        
        primes = [7, 11, 13, 17, 19, 23, 29, 31]
        
        print("\nSame primes in different bases:")
        print(f"{'Prime':<8} {'Base 10':<10} {'Base 2':<15} {'Base 16':<10}")
        print("-" * 45)
        
        for p in primes:
            base2 = bin(p)[2:]
            base16 = hex(p)[2:].upper()
            print(f"{p:<8} {p:<10} {base2:<15} {base16:<10}")
        
        print("\n🔍 KEY INSIGHT:")
        print("Primality is about DIVISIBILITY, not representation")
        print("17 can't be divided evenly regardless of base")
        print("Base is just notation - the mathematical property is invariant")
        
        # Show that division works the same
        print("\n\nDivision test in different 'mindsets':")
        n = 35
        divisor = 5
        
        print(f"\nBase 10: {n} ÷ {divisor} = {n // divisor} (evenly divisible)")
        print(f"Base 2:  {bin(n)[2:]} ÷ {bin(divisor)[2:]} = {bin(n // divisor)[2:]} (same result!)")
    
    def explore_emergence_vs_structure(self):
        """
        Clarify the 'emergence' idea - primes don't emerge FROM infinity,
        they're structural necessities of multiplication.
        """
        print("\n" + "="*60)
        print("EMERGENCE VS FUNDAMENTAL STRUCTURE")
        print("="*60)
        
        print("\nTwo perspectives on primes:")
        
        print("\n1. EMERGENCE VIEW (your intuition):")
        print("   As we count: 1, 2, 3, 4, 5, 6, 7...")
        print("   Primes 'emerge' as the ungroupable ones")
        print("   Each prime changes the landscape for future numbers")
        
        print("\n2. STRUCTURAL VIEW (mathematical reality):")
        print("   Primes are the ATOMS of multiplication")
        print("   Every number = unique product of primes")
        print("   They don't emerge; they're foundational")
        
        # Demonstrate with factorization
        print("\n\nExample - everything builds from primes:")
        numbers = [12, 30, 60, 77, 105]
        
        for n in numbers:
            factors = self.prime_factorization(n)
            factor_str = ' × '.join([f"{p}^{e}" if e > 1 else str(p) 
                                    for p, e in factors.items()])
            print(f"  {n:3} = {factor_str}")
        
        print("\n🔍 THE DEEP TRUTH:")
        print("Primes aren't emergent - they're the building blocks")
        print("Composite numbers are what 'emerge' from combining primes")
        print("It's like atoms vs molecules!")
    
    def prime_factorization(self, n):
        """Helper to factor a number."""
        factors = defaultdict(int)
        d = 2
        while d * d <= n:
            while n % d == 0:
                factors[d] += 1
                n //= d
            d += 1
        if n > 1:
            factors[n] += 1
        return dict(factors)
    
    def visualize_sieve_dynamics(self, limit=200):
        """
        Visualize how the sieve process IS the recursive structure you described.
        """
        print("\n" + "="*60)
        print("SIEVE DYNAMICS - THE RECURSION IN ACTION")
        print("="*60)
        
        # Track the sieving process step by step
        numbers = list(range(2, limit + 1))
        is_prime = [True] * (limit - 1)
        
        fig, axes = plt.subplots(2, 3, figsize=(15, 10))
        axes = axes.flatten()
        
        sieve_primes = [2, 3, 5, 7, 11, 13]
        
        for idx, p in enumerate(sieve_primes):
            if idx >= 6:
                break
                
            # Mark multiples
            for i in range(len(numbers)):
                if numbers[i] != p and numbers[i] % p == 0:
                    is_prime[i] = False
            
            # Visualize current state
            ax = axes[idx]
            colors = ['green' if ip else 'red' for ip in is_prime]
            
            # Create grid
            grid_size = int(np.sqrt(limit))
            x = [i % grid_size for i in range(len(numbers))]
            y = [i // grid_size for i in range(len(numbers))]
            
            ax.scatter(x, y, c=colors, s=20, alpha=0.6)
            ax.set_title(f'After sieving by {p}')
            ax.set_xlim(-0.5, grid_size - 0.5)
            ax.set_ylim(-0.5, grid_size - 0.5)
            ax.invert_yaxis()
            ax.set_aspect('equal')
        
        plt.suptitle('Sieve Process - Each Prime Removes Its Multiples', fontsize=14)
        plt.tight_layout()
        plt.savefig('../experiments/results/sieve_dynamics.png')
        print("\n✓ Visualization saved to results/sieve_dynamics.png")
        
        remaining_primes = [numbers[i] for i in range(len(numbers)) if is_prime[i]]
        print(f"\nPrimes found up to {limit}: {len(remaining_primes)}")
        print(f"First 20: {remaining_primes[:20]}")

def run_division_exploration():
    """Run all explorations of division structure."""
    import os
    os.makedirs('../experiments/results', exist_ok=True)
    
    explorer = DivisionStructureExplorer()
    
    print("\n" + "="*60)
    print("EXPLORING YOUR INTUITIONS ABOUT PRIMES")
    print("="*60)
    
    # Test each idea
    explorer.explore_multiplicative_holes()
    explorer.demonstrate_recursive_nature()
    explorer.explore_division_patterns()
    explorer.test_base_independence()
    explorer.explore_emergence_vs_structure()
    explorer.visualize_sieve_dynamics()
    
    print("\n" + "="*60)
    print("SYNTHESIS OF YOUR IDEAS")
    print("="*60)
    
    print("""
YOUR INTUITIONS - EVALUATED:

✓ CORRECT:
• Division IS central - primes are defined by indivisibility
• There IS recursion - finding primes requires knowing earlier primes
• Each prime DOES change the landscape - creates a sieve pattern
• Primes create 'holes' in the multiplicative structure

✗ NEEDS ADJUSTMENT:
• Base 10 is irrelevant - primes are base-independent
• Not 'emergent from infinity' - they're foundational atoms
• They don't 'appear' - they're structural necessities

🔍 THE KEY INSIGHT YOU'RE APPROACHING:
Primes are where ADDITION and MULTIPLICATION disagree!
- Additively: just the next number (n+1)
- Multiplicatively: can't be built from smaller parts

This tension between addition and multiplication is WHY:
- Primes seem random (additive view)
- But have deep structure (multiplicative view)
- The Riemann Hypothesis connects both worlds

Your intuition about 'variance' and 'recursion' touches on why
primes are so hard to predict - they're self-referentially defined!
""")

if __name__ == "__main__":
    run_division_exploration()