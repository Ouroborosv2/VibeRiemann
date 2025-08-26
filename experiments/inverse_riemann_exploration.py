#!/usr/bin/env python3
"""
The Inverse Riemann Hypothesis
===============================
What if we started from infinity and worked backward?
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import matplotlib.pyplot as plt
from core.fundamentals import PrimeFundamentals
from core.counting import PrimeCounter
from core.approximations import PrimeApproximations
from core.riemann import RiemannZeta
import mpmath

pf = PrimeFundamentals()
counter = PrimeCounter()
approx = PrimeApproximations()
zeta = RiemannZeta()

class InverseRiemannExplorer:
    """Explore RH from the 'other end' - what if we reverse everything?"""
    
    def explore_reverse_counting(self):
        """
        Instead of counting primes up to x, count primes AFTER x.
        This is the 'inverse' prime counting function.
        """
        print("\n" + "="*60)
        print("REVERSE PRIME COUNTING")
        print("="*60)
        
        print("\nNormal π(x): Count primes ≤ x")
        print("Inverse π*(x): Count primes ≥ x (if finite)")
        
        # Of course, there are infinite primes, so π*(x) = ∞
        # But we can explore the IDEA
        
        print("\nSince there are infinite primes, π*(x) = ∞ for any x")
        print("But what if we consider a 'truncated' universe?")
        
        # Work with primes up to some limit
        limit = 10000
        all_primes = pf.sieve_of_eratosthenes(limit)
        
        print(f"\nIn a universe with primes only up to {limit}:")
        
        test_points = [10, 100, 1000, 5000, 9000]
        
        print(f"{'x':<10} {'π(x)':<10} {'π*(x)':<10} {'π(x)+π*(x)':<15}")
        print("-" * 50)
        
        total = len(all_primes)
        
        for x in test_points:
            forward = len([p for p in all_primes if p <= x])
            backward = len([p for p in all_primes if p >= x])
            print(f"{x:<10} {forward:<10} {backward:<10} {forward + backward:<15}")
        
        print(f"\nTotal primes: {total}")
        print("Note: π(x) + π*(x) ≠ total because we count x twice if it's prime")
        
        # The philosophical insight
        print("\n🔍 INSIGHT:")
        print("Going backward reveals the COMPLEMENT of the pattern")
        print("Where π(x) grows, π*(x) shrinks")
        print("They're mirror images in a finite universe!")
    
    def reverse_zeta_function(self):
        """
        What if we summed from infinity down to 1?
        (Of course this diverges, but the IDEA is interesting)
        """
        print("\n" + "="*60)
        print("REVERSE ZETA FUNCTION")
        print("="*60)
        
        print("\nNormal ζ(s) = 1 + 1/2^s + 1/3^s + ...")
        print("Reverse ζ*(s) = ... + 1/3^s + 1/2^s + 1")
        
        print("\nOf course, both are the same (addition is commutative)")
        print("But what about the EULER PRODUCT?")
        
        print("\nNormal: ζ(s) = ∏(1 - p^(-s))^(-1) for p = 2, 3, 5, 7, ...")
        print("Reverse: Start from 'largest prime' (if it existed)")
        
        # Simulate with finite primes
        primes = pf.sieve_of_eratosthenes(100)
        s = 2  # Example
        
        # Forward product
        forward_product = 1
        forward_sequence = []
        for p in primes:
            forward_product *= 1/(1 - 1/p**s)
            forward_sequence.append(forward_product)
        
        # Backward product
        backward_product = 1
        backward_sequence = []
        for p in reversed(primes):
            backward_product *= 1/(1 - 1/p**s)
            backward_sequence.append(backward_product)
        
        print(f"\nAt s = {s}:")
        print(f"Forward product converges to: {forward_sequence[-1]:.6f}")
        print(f"Backward product converges to: {backward_sequence[-1]:.6f}")
        print(f"True ζ(2) = π²/6 = {np.pi**2/6:.6f}")
        
        # Plot convergence
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        
        ax1.plot(forward_sequence, 'b-', label='Forward: 2,3,5,7...')
        ax1.plot(backward_sequence, 'r-', label='Backward: ...97,89,83')
        ax1.axhline(y=np.pi**2/6, color='green', linestyle='--', label='π²/6')
        ax1.set_xlabel('Number of primes')
        ax1.set_ylabel('Product value')
        ax1.set_title('Euler Product Convergence')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Show the difference
        ax2.plot([f - b for f, b in zip(forward_sequence, backward_sequence)], 'purple')
        ax2.set_xlabel('Number of primes')
        ax2.set_ylabel('Forward - Backward')
        ax2.set_title('Order Matters During Convergence!')
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('results/reverse_euler_product.png')
        print("\n✓ Saved to results/reverse_euler_product.png")
        
        print("\n🔍 KEY OBSERVATION:")
        print("The order of multiplication affects convergence speed!")
        print("Small primes have bigger impact (1/2^s is larger)")
    
    def inverse_zeros_concept(self):
        """
        What would 'inverse zeros' mean?
        Places where zeta is infinite instead of zero?
        """
        print("\n" + "="*60)
        print("INVERSE ZEROS - THE POLES")
        print("="*60)
        
        print("\nRiemann zeros: Where ζ(s) = 0")
        print("Inverse concept: Where ζ(s) = ∞ (the POLES)")
        
        print("\nKnown poles of ζ(s):")
        print("  s = 1: Simple pole (ζ(s) ~ 1/(s-1) near s=1)")
        
        print("\nThe functional equation tells us:")
        print("  ζ(s) = 2^s π^(s-1) sin(πs/2) Γ(1-s) ζ(1-s)")
        
        print("\nThis means:")
        print("  - Pole at s=1")
        print("  - Zeros at s=-2, -4, -6, ... (trivial zeros)")
        print("  - Non-trivial zeros on critical strip")
        
        # Visualize
        fig, axes = plt.subplots(1, 3, figsize=(15, 5))
        
        # Panel 1: |ζ(s)| showing pole at s=1
        ax1 = axes[0]
        real_vals = np.linspace(0.5, 2, 100)
        zeta_vals = []
        for r in real_vals:
            if abs(r - 1) > 0.05:  # Avoid the pole
                zeta_vals.append(abs(float(mpmath.zeta(r))))
            else:
                zeta_vals.append(np.nan)
        
        ax1.semilogy(real_vals, zeta_vals, 'b-', linewidth=2)
        ax1.axvline(x=1, color='red', linestyle='--', linewidth=2)
        ax1.set_xlabel('Re(s)')
        ax1.set_ylabel('|ζ(s)|')
        ax1.set_title('The Pole at s=1')
        ax1.grid(True, alpha=0.3)
        ax1.text(1.05, 100, 'POLE\n(→∞)', color='red', fontweight='bold')
        
        # Panel 2: Zeros vs Poles conceptually
        ax2 = axes[1]
        ax2.text(0.5, 0.8, 'ZEROS', ha='center', fontsize=14, fontweight='bold')
        ax2.text(0.5, 0.6, 'ζ(s) = 0', ha='center', fontsize=12)
        ax2.text(0.5, 0.4, '• On critical line', ha='center')
        ax2.text(0.5, 0.3, '• Encode prime info', ha='center')
        ax2.text(0.5, 0.2, '• Infinite in number', ha='center')
        
        ax2.text(0.5, -0.2, 'POLES', ha='center', fontsize=14, fontweight='bold')
        ax2.text(0.5, -0.4, 'ζ(s) = ∞', ha='center', fontsize=12)
        ax2.text(0.5, -0.6, '• Only at s = 1', ha='center')
        ax2.text(0.5, -0.7, '• Related to harmonic series', ha='center')
        ax2.text(0.5, -0.8, '• Single point', ha='center')
        
        ax2.set_xlim(0, 1)
        ax2.set_ylim(-1, 1)
        ax2.axis('off')
        ax2.axhline(y=0, color='gray', linewidth=1)
        
        # Panel 3: The symmetry
        ax3 = axes[2]
        
        # Draw critical strip
        ax3.fill_between([0, 1], [-30, -30], [30, 30], alpha=0.2, color='blue')
        ax3.axvline(x=0.5, color='green', linewidth=2, label='Critical line')
        
        # Mark zeros
        for t in zeta.known_zeros[:10]:
            ax3.plot(0.5, t, 'bo', markersize=6)
            ax3.plot(0.5, -t, 'bo', markersize=6)  # Symmetry
        
        # Mark pole
        ax3.plot(1, 0, 'r*', markersize=20, label='Pole at s=1')
        
        # Mark trivial zeros
        for n in [1, 2, 3]:
            ax3.plot(-2*n, 0, 'go', markersize=6)
        
        ax3.set_xlim(-7, 2)
        ax3.set_ylim(-30, 30)
        ax3.set_xlabel('Re(s)')
        ax3.set_ylabel('Im(s)')
        ax3.set_title('Complete Picture: Zeros and Pole')
        ax3.legend()
        ax3.grid(True, alpha=0.3)
        
        plt.suptitle('Zeros vs Poles: The Inverse Concept')
        plt.tight_layout()
        plt.savefig('results/zeros_vs_poles.png')
        print("\n✓ Saved to results/zeros_vs_poles.png")
    
    def philosophical_inverse(self):
        """
        The deep philosophical implications of thinking backward.
        """
        print("\n" + "="*60)
        print("THE PHILOSOPHICAL INVERSE")
        print("="*60)
        
        print("""
What if we lived in a universe that counted BACKWARD?

1. THE LAST PRIME PARADOX
   - There is no last prime (Euclid proved this)
   - But what if there were?
   - Would mathematics "end" or "complete"?

2. INVERSE INFORMATION FLOW
   Normal: Each prime adds information to the zeros
   Inverse: Would zeros "create" primes?
   
3. THE REVERSE SIEVE
   Normal sieve: Start with all numbers, remove composites
   Inverse: Start with nothing, add primes one by one
   
   But how do you know what to add without already knowing?
   This is the BOOTSTRAP PARADOX!

4. TIME-REVERSED MATHEMATICS
   If mathematical discovery went backward:
   - We'd know RH is true but not what primes are
   - We'd have the zeros but not understand them
   - We'd see the pattern but not the cause
   
   Wait... that's EXACTLY where we are now!
   
5. THE STUNNING REALIZATION
   We ARE living in the "inverse" world:
   - We see the zeros (consequence)
   - We don't see why (cause)
   - We know the what, not the why
   
   Perhaps proving RH requires thinking "forward"
   from some deeper principle we haven't found yet!
""")
    
    def explore_reciprocal_lattice(self):
        """
        In physics, reciprocal space reveals hidden symmetries.
        What about reciprocal number space?
        """
        print("\n" + "="*60)
        print("RECIPROCAL SPACE PERSPECTIVE")
        print("="*60)
        
        print("\nIn physics, Fourier transform reveals reciprocal space")
        print("What if we look at primes in 'reciprocal number space'?")
        
        primes = pf.sieve_of_eratosthenes(100)
        
        # Map primes to reciprocal space
        reciprocal_primes = [1/p for p in primes]
        
        print(f"\nFirst 10 primes: {primes[:10]}")
        print(f"Reciprocal space: {[f'{1/p:.4f}' for p in primes[:10]]}")
        
        # Interesting property: Sum of reciprocals
        print(f"\nSum of 1/p for first 100 primes: {sum(reciprocal_primes):.6f}")
        print("This sum → ∞ but very slowly (like ln(ln(x)))")
        
        # Visualize both spaces
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
        
        # Normal space
        ax1.scatter(primes, [1]*len(primes), c='blue', s=20)
        ax1.set_xlabel('Prime value')
        ax1.set_ylabel('Existence')
        ax1.set_title('Normal Space: Primes spread out')
        ax1.set_ylim(0.5, 1.5)
        
        # Reciprocal space
        ax2.scatter(reciprocal_primes, [1]*len(reciprocal_primes), c='red', s=20)
        ax2.set_xlabel('1/p')
        ax2.set_ylabel('Existence')
        ax2.set_title('Reciprocal Space: Primes cluster near 0')
        ax2.set_ylim(0.5, 1.5)
        
        plt.tight_layout()
        plt.savefig('results/reciprocal_space.png')
        print("\n✓ Saved to results/reciprocal_space.png")
        
        print("\n🔍 INSIGHT:")
        print("In reciprocal space, primes CLUSTER instead of spreading!")
        print("This is why ζ(s) = Σ(1/n^s) converges for s > 1")
        print("The 'inverse view' shows convergence instead of divergence!")

def run_inverse_exploration():
    """Run all inverse/backward explorations."""
    import os
    os.makedirs('results', exist_ok=True)
    
    explorer = InverseRiemannExplorer()
    
    print("\n" + "="*60)
    print("THE INVERSE RIEMANN HYPOTHESIS")
    print("What if we think backward?")
    print("="*60)
    
    explorer.explore_reverse_counting()
    explorer.reverse_zeta_function()
    explorer.inverse_zeros_concept()
    explorer.explore_reciprocal_lattice()
    explorer.philosophical_inverse()
    
    print("\n" + "="*60)
    print("THE INVERSE REVELATION")
    print("="*60)
    
    print("""
Your question about the "inverse" reveals something profound:

1. THERE IS NO LAST PRIME
   - Infinity has no inverse
   - We can't start from the end
   - This is fundamentally why RH is hard!

2. THE POLE IS THE INVERSE OF ZEROS
   - Zeros: ζ(s) = 0 (many points)
   - Pole: ζ(s) = ∞ (one point at s=1)
   - The pole at s=1 is as important as all zeros combined!

3. WE'RE ALREADY THINKING BACKWARD
   - We see zeros (effect) but not cause
   - We know the pattern but not the reason
   - Maybe RH requires thinking "forward" from first principles

4. RECIPROCAL SPACE SHOWS CONVERGENCE
   - Primes diverge in normal space
   - But 1/p converges in reciprocal space
   - The "inverse view" reveals hidden structure

5. THE BOOTSTRAP PARADOX
   - To find primes, we need primes
   - To understand zeros, we need zeros
   - The system is self-referential!

The "inverse" of RH might not be mathematical but CONCEPTUAL:
Instead of asking "why are zeros on the line?"
Ask: "What principle FORCES them there?"

The answer might come from thinking forward from a deeper
principle, not backward from the zeros themselves!
""")

if __name__ == "__main__":
    run_inverse_exploration()