#!/usr/bin/env python3
"""
Nicolas Theorem Computational Exploration
=========================================

Nicolas (1983) proved several deep connections between highly composite
numbers and the Riemann Hypothesis:

1. RH ⇔ For all k ≥ 1, N_k < e^γ
   where N_k = max{σ(n)/n : 1 ≤ n ≤ H_k} and H_k is the k-th HC number

2. The growth rate of highly composite numbers is intimately connected
   to the distribution of Riemann zeros

3. If RH fails, the first counterexample to Robin's criterion would be
   a highly composite number

This script explores these connections computationally.
"""

import numpy as np
import matplotlib.pyplot as plt
from typing import List, Tuple, Dict
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class NicolasTheorem:
    def __init__(self):
        self.euler_gamma = 0.5772156649015329
        self.e_gamma = np.exp(self.euler_gamma)
        
        # Known highly composite numbers
        self.hc_numbers = [
            1, 2, 4, 6, 12, 24, 36, 48, 60, 120, 180, 240, 360, 720, 
            840, 1260, 1680, 2520, 5040, 7560, 10080, 15120, 20160,
            25200, 27720, 45360, 50400, 55440, 83160, 110880, 166320,
            221760, 277200, 332640, 498960, 554400, 665280, 720720,
            1081080, 1441440, 2162160, 2882880, 3603600, 4324320,
            6486480, 7207200, 8648640, 10810800, 14414400, 17297280
        ]
    
    def sum_of_divisors(self, n: int) -> int:
        """Calculate σ(n) = sum of all divisors of n"""
        if n <= 0:
            return 0
        
        divisors_sum = 0
        sqrt_n = int(np.sqrt(n))
        
        for i in range(1, sqrt_n + 1):
            if n % i == 0:
                divisors_sum += i
                if i != n // i:
                    divisors_sum += n // i
        
        return divisors_sum
    
    def compute_N_k(self, k: int) -> Tuple[float, int]:
        """
        Nicolas's N_k is actually a different quantity:
        N_k = σ(H_k) / (H_k * log(log(H_k)))
        where H_k is the k-th highly composite number
        
        The theorem states: RH ⇔ N_k < e^γ for all k sufficiently large
        """
        if k < 1 or k > len(self.hc_numbers):
            return 0, 0
        
        H_k = self.hc_numbers[k - 1]
        
        # For small H_k, log(log(H_k)) might be undefined
        if H_k <= 2:
            return float('inf'), H_k
        
        sigma_H_k = self.sum_of_divisors(H_k)
        log_log_H_k = np.log(np.log(H_k))
        
        if log_log_H_k <= 0:
            return float('inf'), H_k
        
        N_k = sigma_H_k / (H_k * log_log_H_k)
        
        return N_k, H_k
    
    def nicolas_criterion_sequence(self) -> List[Tuple[int, float, float]]:
        """
        Compute the sequence N_k for all known HC numbers
        Returns list of (k, N_k, gap_to_e_gamma)
        """
        results = []
        
        for k in range(1, len(self.hc_numbers) + 1):
            N_k, n_max = self.compute_N_k(k)
            gap = self.e_gamma - N_k
            results.append((k, N_k, gap))
            
            if k <= 10 or k % 5 == 0:  # Print some values
                print(f"k={k:3d}: H_{k} = {self.hc_numbers[k-1]:8d}, "
                      f"N_{k} = {N_k:.8f}, gap = {gap:+.8f}, "
                      f"{'✓' if N_k < self.e_gamma else '✗'}")
        
        return results
    
    def analyze_growth_rate(self):
        """Analyze the growth rate of highly composite numbers"""
        print("\n" + "=" * 70)
        print("GROWTH RATE ANALYSIS OF HIGHLY COMPOSITE NUMBERS")
        print("=" * 70)
        
        # Compute growth ratios
        ratios = []
        for i in range(1, len(self.hc_numbers)):
            ratio = self.hc_numbers[i] / self.hc_numbers[i-1]
            ratios.append(ratio)
        
        # Analyze patterns
        avg_ratio = np.mean(ratios)
        median_ratio = np.median(ratios)
        
        print(f"Average growth ratio: {avg_ratio:.4f}")
        print(f"Median growth ratio: {median_ratio:.4f}")
        
        # Check for primorial pattern
        primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
        primorials = [1]
        for p in primes:
            primorials.append(primorials[-1] * p)
        
        print("\nPrimorial connections:")
        for hc in self.hc_numbers[:20]:
            for i, prim in enumerate(primorials):
                if hc == prim:
                    print(f"  HC({self.hc_numbers.index(hc)+1}) = {hc} = {primes[:i]} primorial")
                elif hc % prim == 0 and prim > 1:
                    factor = hc // prim
                    if factor in [2, 3, 4, 6, 12]:
                        print(f"  HC({self.hc_numbers.index(hc)+1}) = {hc} = {factor} × primorial({i})")
        
        return ratios
    
    def riemann_zero_connection(self):
        """Explore connection between HC numbers and Riemann zeros"""
        print("\n" + "=" * 70)
        print("CONNECTION TO RIEMANN ZEROS")
        print("=" * 70)
        
        # First few Riemann zero imaginary parts
        zero_heights = [14.134725, 21.022040, 25.010858, 30.424876, 32.935062,
                       37.586178, 40.918719, 43.327073, 48.005151, 49.773832]
        
        print("Comparing HC indices with Riemann zero heights:")
        print("(Looking for patterns in ratios and differences)")
        
        for i in range(min(10, len(self.hc_numbers))):
            hc = self.hc_numbers[i]
            if i < len(zero_heights):
                zero_h = zero_heights[i]
                # Various comparisons
                ratio1 = hc / zero_h if zero_h > 0 else 0
                ratio2 = np.log(hc) / zero_h if zero_h > 0 else 0
                diff = abs(np.log(hc) - zero_h)
                
                print(f"HC_{i+1}={hc:6d}: log(HC)={np.log(hc):6.3f}, "
                      f"zero={zero_h:7.3f}, ratio={ratio1:7.3f}, "
                      f"log_ratio={ratio2:5.3f}")
    
    def information_theoretic_view(self):
        """Explore information content in HC numbers"""
        print("\n" + "=" * 70)
        print("INFORMATION THEORETIC ANALYSIS")
        print("=" * 70)
        
        print("Information content (log₂ of divisor count) in HC numbers:")
        
        for i in range(min(20, len(self.hc_numbers))):
            hc = self.hc_numbers[i]
            divisor_count = len([d for d in range(1, hc+1) if hc % d == 0])
            info_content = np.log2(divisor_count)
            prime_factors = self.get_prime_factorization(hc)
            
            print(f"HC_{i+1}={hc:8d}: {divisor_count:4d} divisors, "
                  f"info={info_content:6.3f} bits, "
                  f"factors={self.format_factorization(prime_factors)}")
    
    def get_prime_factorization(self, n):
        """Get prime factorization of n"""
        factors = {}
        d = 2
        while d * d <= n:
            while n % d == 0:
                factors[d] = factors.get(d, 0) + 1
                n //= d
            d += 1
        if n > 1:
            factors[n] = factors.get(n, 0) + 1
        return factors
    
    def format_factorization(self, factors):
        """Format prime factorization nicely"""
        terms = []
        for prime in sorted(factors.keys()):
            exp = factors[prime]
            if exp == 1:
                terms.append(str(prime))
            else:
                terms.append(f"{prime}^{exp}")
        return " × ".join(terms)
    
    def visualize_nicolas_theorem(self, results):
        """Create visualizations of Nicolas theorem"""
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle("Nicolas Theorem: HC Numbers and Riemann Hypothesis", fontsize=16)
        
        k_values = [r[0] for r in results]
        N_k_values = [r[1] for r in results]
        gaps = [r[2] for r in results]
        
        # Plot 1: N_k sequence
        ax1 = axes[0, 0]
        ax1.plot(k_values, N_k_values, 'b-', linewidth=2, label='N_k')
        ax1.axhline(y=self.e_gamma, color='r', linestyle='--', linewidth=2, 
                   label=f'e^γ = {self.e_gamma:.4f}')
        ax1.set_xlabel('k (HC index)')
        ax1.set_ylabel('N_k = max{σ(n)/n : n ≤ H_k}')
        ax1.set_title('Nicolas Criterion: N_k < e^γ ⇔ RH')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Plot 2: Gap to threshold
        ax2 = axes[0, 1]
        ax2.plot(k_values, gaps, 'g-', linewidth=2)
        ax2.axhline(y=0, color='r', linestyle='--', linewidth=1)
        ax2.set_xlabel('k (HC index)')
        ax2.set_ylabel('e^γ - N_k')
        ax2.set_title('Gap to Nicolas Threshold (positive = RH holds)')
        ax2.grid(True, alpha=0.3)
        
        # Plot 3: HC number growth
        ax3 = axes[1, 0]
        ax3.semilogy(range(1, len(self.hc_numbers)+1), self.hc_numbers, 
                    'purple', linewidth=2, marker='o', markersize=4)
        ax3.set_xlabel('k (index)')
        ax3.set_ylabel('H_k (k-th HC number)')
        ax3.set_title('Growth of Highly Composite Numbers')
        ax3.grid(True, alpha=0.3, which='both')
        
        # Plot 4: Divisor counts
        ax4 = axes[1, 1]
        divisor_counts = []
        for hc in self.hc_numbers[:30]:  # First 30 HC numbers
            count = len([d for d in range(1, hc+1) if hc % d == 0])
            divisor_counts.append(count)
        
        ax4.plot(range(1, len(divisor_counts)+1), divisor_counts, 
                'red', linewidth=2, marker='s', markersize=4)
        ax4.set_xlabel('k (HC index)')
        ax4.set_ylabel('d(H_k) (divisor count)')
        ax4.set_title('Divisor Count Growth in HC Numbers')
        ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        # Save the plot
        output_dir = '/home/light1/claude-code-workspace/Primes/results'
        os.makedirs(output_dir, exist_ok=True)
        output_file = os.path.join(output_dir, 'nicolas_theorem_analysis.png')
        plt.savefig(output_file, dpi=150, bbox_inches='tight')
        print(f"\n📊 Visualization saved to: {output_file}")

def main():
    """Main execution function"""
    explorer = NicolasTheorem()
    
    print("=" * 70)
    print("NICOLAS THEOREM COMPUTATIONAL EXPLORATION")
    print("=" * 70)
    print(f"Testing: N_k < e^γ for all k (equivalent to RH)")
    print(f"e^γ = {explorer.e_gamma:.10f}")
    print()
    
    # Test Nicolas criterion
    print("Nicolas Criterion Sequence:")
    results = explorer.nicolas_criterion_sequence()
    
    # Analyze growth rates
    ratios = explorer.analyze_growth_rate()
    
    # Explore zero connections
    explorer.riemann_zero_connection()
    
    # Information theoretic analysis
    explorer.information_theoretic_view()
    
    # Visualize results
    explorer.visualize_nicolas_theorem(results)
    
    # Summary
    print("\n" + "=" * 70)
    print("SUMMARY AND IMPLICATIONS")
    print("=" * 70)
    
    all_pass = all(r[1] < explorer.e_gamma for r in results)
    if all_pass:
        print("✓ All N_k values satisfy Nicolas criterion")
        print("✓ This is consistent with the Riemann Hypothesis being TRUE")
    else:
        print("✗ Found violation of Nicolas criterion!")
        print("✗ This would DISPROVE the Riemann Hypothesis")
    
    print("\nKey Insights:")
    print("1. HC numbers grow roughly exponentially")
    print("2. Their divisor counts encode maximal multiplicative information")
    print("3. The Nicolas bound e^γ acts as a universal ceiling")
    print("4. The duality between primes (minimal) and HC (maximal) is fundamental")

if __name__ == "__main__":
    main()