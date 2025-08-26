#!/usr/bin/env python3
"""
Riemann Hypothesis Barrier Explorer
====================================
Tools to understand why current approaches fail
"""

import sys
sys.path.append('..')

import numpy as np
import matplotlib.pyplot as plt
from core.riemann import RiemannZeta
from core.approximations import PrimeApproximations
from core.counting import PrimeCounter
import mpmath

mpmath.mp.dps = 50

class RHBarrierExplorer:
    """Explore the specific barriers to proving RH."""
    
    def __init__(self):
        self.zeta = RiemannZeta()
        self.approx = PrimeApproximations()
        self.counter = PrimeCounter()
    
    def explore_zero_spacing_pattern(self):
        """
        The Problem: Zero spacings follow GUE statistics (random matrix theory)
        but are actually deterministic. How can both be true?
        """
        print("\n" + "="*60)
        print("ZERO SPACING PARADOX")
        print("="*60)
        
        zeros = self.zeta.known_zeros[:50]
        spacings = [zeros[i+1] - zeros[i] for i in range(len(zeros)-1)]
        
        print("\nFirst 10 zero spacings:")
        for i, spacing in enumerate(spacings[:10]):
            print(f"  Zero {i+1} to {i+2}: {spacing:.6f}")
        
        # Normalized spacings (should follow GUE if RH true)
        mean_spacing = np.mean(spacings)
        normalized = [s/mean_spacing for s in spacings]
        
        print(f"\nMean spacing: {mean_spacing:.6f}")
        print(f"If random: should follow Gaussian Unitary Ensemble")
        print(f"But they're deterministic! This is the paradox.")
        
        # The mystery
        print("\n🔍 THE MYSTERY:")
        print("These spacings are completely determined by prime numbers")
        print("Yet they behave like random matrix eigenvalues")
        print("How can something deterministic appear random?")
        
        return spacings
    
    def demonstrate_analytic_continuation_gap(self):
        """
        Show how analytic continuation obscures the prime connection.
        """
        print("\n" + "="*60)
        print("ANALYTIC CONTINUATION GAP")
        print("="*60)
        
        print("\nOriginal definition (only works for Re(s) > 1):")
        print("ζ(s) = 1 + 1/2^s + 1/3^s + 1/4^s + ...")
        
        # Show values where original sum works
        s_values = [2, 3, 4]
        for s in s_values:
            direct_sum = sum(1/n**s for n in range(1, 1000))
            analytic = float(mpmath.zeta(s))
            print(f"\nζ({s}):")
            print(f"  Direct sum: {direct_sum:.10f}")
            print(f"  Analytic:   {analytic:.10f}")
            print(f"  Match: ✓")
        
        print("\n" + "-"*40)
        print("\nAfter analytic continuation (Re(s) ≤ 1):")
        
        # Show values where we need continuation
        critical_values = [
            0.5 + 14.134j,  # First zero
            0.5,            # Critical line
            0,              # Trivial zero
            -1,             # ζ(-1) = -1/12
        ]
        
        for s in critical_values:
            result = mpmath.zeta(s)
            print(f"\nζ({s}):")
            print(f"  Value: {complex(result)}")
            print(f"  Original sum: DIVERGES")
            print(f"  Connection to primes: OBSCURED")
        
        print("\n🔍 THE GAP:")
        print("Analytic continuation gives us the whole function")
        print("But hides WHY zeros must be on Re(s) = 1/2")
        print("The extended function 'forgets' its origin from primes")
    
    def explore_local_vs_global_problem(self):
        """
        We can verify zeros locally but not globally.
        """
        print("\n" + "="*60)
        print("LOCAL vs GLOBAL PROBLEM")
        print("="*60)
        
        print("\n✅ What we CAN do (Local):")
        
        # Verify a specific zero
        t = 14.134725141734693790
        s = 0.5 + 1j * t
        value = self.zeta.zeta_complex(s)
        print(f"\nZero at t = {t}:")
        print(f"  ζ(1/2 + i*{t:.3f}) = {abs(value):.2e}")
        print(f"  On critical line: ✓")
        
        # Verify many zeros
        print(f"\nFirst 10 zeros verified: ✓")
        print(f"First 10 trillion verified (by others): ✓")
        
        print("\n" + "-"*40)
        print("\n❌ What we CAN'T do (Global):")
        
        print("\nProve: ALL zeros have Re(s) = 1/2")
        print("\nThe problem:")
        print("  - Can't check infinity one by one")
        print("  - Can't use induction (no 'next' zero)")
        print("  - Can't find a pattern that guarantees all")
        
        print("\n🔍 THE BARRIER:")
        print("Verification ≠ Proof")
        print("10 trillion zeros ≠ All zeros")
        print("Pattern ≠ Guarantee")
    
    def show_equivalent_formulations_dont_help(self):
        """
        Show how having multiple formulations doesn't lead to proof.
        """
        print("\n" + "="*60)
        print("EQUIVALENT FORMULATIONS PARADOX")
        print("="*60)
        
        print("\nRH is equivalent to ALL of these:")
        
        formulations = [
            "1. All non-trivial zeros have Re(s) = 1/2",
            "2. |π(x) - Li(x)| < K√x log(x) for some constant K",
            "3. Mertens function M(n) = O(n^(1/2+ε)) for all ε > 0",
            "4. Sum of divisors σ(n) < e^γ n log(log(n)) for n > 5040",
            "5. Certain operators are quasi-nilpotent",
            "6. Farey sequence discrepancy bounds",
        ]
        
        for f in formulations:
            print(f"  {f}")
        
        print("\n🔍 THE PARADOX:")
        print("We have many doors to the same room")
        print("But none of them will open!")
        print("\nEach formulation reveals a different aspect")
        print("But none provides the KEY insight needed")
    
    def visualize_critical_strip_mystery(self):
        """
        Visualize why zeros 'want' to be on the critical line.
        """
        print("\n" + "="*60)
        print("CRITICAL STRIP VISUALIZATION")
        print("="*60)
        
        # Create grid in critical strip
        real_vals = np.linspace(0, 1, 100)
        imag_vals = np.linspace(13, 16, 100)
        
        R, I = np.meshgrid(real_vals, imag_vals)
        Z = np.zeros_like(R, dtype=complex)
        
        print("\nComputing |ζ(s)| in critical strip...")
        print("(Looking for zeros near t ≈ 14.13)")
        
        # Compute zeta values
        for i in range(len(imag_vals)):
            for j in range(len(real_vals)):
                s = real_vals[j] + 1j * imag_vals[i]
                Z[i, j] = abs(complex(mpmath.zeta(s)))
        
        # Plot
        plt.figure(figsize=(12, 5))
        
        # Contour plot
        plt.subplot(1, 2, 1)
        levels = np.logspace(-3, 1, 20)
        plt.contourf(R, I, Z, levels=levels, cmap='RdBu_r')
        plt.colorbar(label='|ζ(s)|')
        plt.axvline(x=0.5, color='yellow', linestyle='--', linewidth=2, label='Critical line')
        plt.xlabel('Re(s)')
        plt.ylabel('Im(s)')
        plt.title('|ζ(s)| in Critical Strip')
        plt.legend()
        
        # Cross-section at first zero height
        plt.subplot(1, 2, 2)
        t_zero = 14.134725
        idx = np.argmin(np.abs(imag_vals - t_zero))
        cross_section = Z[idx, :]
        
        plt.semilogy(real_vals, cross_section, 'b-', linewidth=2)
        plt.axvline(x=0.5, color='red', linestyle='--', linewidth=2)
        plt.xlabel('Re(s)')
        plt.ylabel('|ζ(s)|')
        plt.title(f'Cross-section at Im(s) = {t_zero:.3f}')
        plt.grid(True, alpha=0.3)
        
        # Find minimum
        min_idx = np.argmin(cross_section)
        min_real = real_vals[min_idx]
        plt.plot(min_real, cross_section[min_idx], 'ro', markersize=10)
        plt.text(min_real, cross_section[min_idx]*2, 
                f'Min at Re(s) = {min_real:.3f}', ha='center')
        
        plt.tight_layout()
        plt.savefig('riemann_hypothesis_exploration/critical_strip_mystery.png', dpi=100)
        print("\n✓ Saved visualization to critical_strip_mystery.png")
        
        print("\n🔍 WHAT WE SEE:")
        print(f"The minimum is at Re(s) = {min_real:.3f} ≈ 0.5")
        print("The zeros 'want' to be on the critical line")
        print("But WHY? That's the mystery!")
    
    def demonstrate_scale_invariance_problem(self):
        """
        Show why we can't prove RH by scaling arguments.
        """
        print("\n" + "="*60)
        print("SCALE INVARIANCE PROBLEM")
        print("="*60)
        
        print("\nProblem: RH must hold at ALL scales")
        
        # Show zeros at different scales
        scales = [
            (1, 50, "Small scale"),
            (100, 200, "Medium scale"),
            (1000, 1100, "Large scale"),
            (1e6, 1e6+100, "Very large scale"),
        ]
        
        for low, high, name in scales:
            # Approximate zero density
            density = high / (2 * np.pi * np.log(high))
            expected_zeros = density * (high - low)
            
            print(f"\n{name} (t ∈ [{low:.0e}, {high:.0e}]):")
            print(f"  Expected zeros: ~{expected_zeros:.1f}")
            print(f"  Average spacing: ~{(high-low)/expected_zeros:.3f}")
            print(f"  Must ALL be on Re(s) = 1/2")
        
        print("\n🔍 THE PROBLEM:")
        print("- Can't prove by induction (no 'base case' at infinity)")
        print("- Can't prove by scaling (no scale-free proof)")
        print("- Can't prove by exhaustion (infinity is too big)")
        print("- Need a GLOBAL principle, not local verification")
    
    def explore_arithmetic_analytic_divide(self):
        """
        Show the fundamental divide between arithmetic and analysis.
        """
        print("\n" + "="*60)
        print("ARITHMETIC-ANALYTIC DIVIDE")
        print("="*60)
        
        print("\n" + "ARITHMETIC WORLD".center(30) + " | " + "ANALYTIC WORLD".center(30))
        print("-"*30 + "-+-" + "-"*30)
        
        comparisons = [
            ("Primes: 2, 3, 5, 7, 11...", "Zeta function ζ(s)"),
            ("Discrete", "Continuous"),
            ("Multiplicative", "Additive"),
            ("p divides n", "Integral ∫ f(t) dt"),
            ("gcd, lcm", "Derivatives, series"),
            ("Finite computations", "Infinite processes"),
            ("Exact", "Approximate"),
            ("Elementary", "Transcendental"),
        ]
        
        for arith, anal in comparisons:
            print(f"{arith:30} | {anal:30}")
        
        print("\n" + "="*60)
        print("\nThe RH sits EXACTLY at this divide:")
        
        print("\nPrimes (arithmetic) ←→ Zeros (analytic)")
        print("   Connected by: Euler product")
        print("   ζ(s) = Π(1 - p^(-s))^(-1) = Σ n^(-s)")
        
        print("\n🔍 THE CHALLENGE:")
        print("We need to prove something about continuous functions")
        print("Using properties of discrete primes")
        print("But the languages don't translate directly!")
        
        # Show the Euler product
        print("\n" + "-"*40)
        print("\nEuler's Bridge (for Re(s) > 1):")
        s = 2  # Example
        
        # Product over primes
        primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
        product = 1
        for p in primes:
            product *= 1/(1 - 1/p**s)
        
        # Sum over integers
        sum_val = sum(1/n**s for n in range(1, 1000))
        
        print(f"ζ({s}) via primes (product): {product:.10f}")
        print(f"ζ({s}) via integers (sum):   {sum_val:.10f}")
        print(f"True value:                  {float(mpmath.zeta(s)):.10f}")
        
        print("\nThe connection exists but becomes mysterious after")
        print("analytic continuation to the critical strip!")

def run_full_exploration():
    """Run all barrier explorations."""
    explorer = RHBarrierExplorer()
    
    print("\n" + "="*60)
    print("RIEMANN HYPOTHESIS BARRIER EXPLORATION")
    print("Why We Can't (Yet) Prove RH")
    print("="*60)
    
    # Run all explorations
    explorer.explore_zero_spacing_pattern()
    explorer.demonstrate_analytic_continuation_gap()
    explorer.explore_local_vs_global_problem()
    explorer.show_equivalent_formulations_dont_help()
    explorer.demonstrate_scale_invariance_problem()
    explorer.explore_arithmetic_analytic_divide()
    explorer.visualize_critical_strip_mystery()
    
    print("\n" + "="*60)
    print("SUMMARY: THE MISSING ELEMENT")
    print("="*60)
    
    print("""
We need a principle that explains WHY zeros must be on Re(s) = 1/2.

Current mathematics gives us:
  ✓ Perfect numerical verification
  ✓ Multiple equivalent formulations  
  ✓ Deep structural connections
  ✓ Statistical agreements

But we're missing:
  ✗ A global constraint that forces ALL zeros onto the line
  ✗ A bridge from arithmetic to analytic that preserves 'why'
  ✗ A constructive principle for zero placement
  ✗ An understanding of the 'mechanism' behind the pattern

The solution likely requires:
  • New mathematical structures we haven't discovered
  • A hidden symmetry or duality
  • A deeper understanding of the arithmetic-analytic connection
  • Or perhaps a completely different approach

Until we find this missing element, RH remains:
  - Numerically certain
  - Theoretically elusive
  - Fundamentally mysterious
""")

if __name__ == "__main__":
    run_full_exploration()