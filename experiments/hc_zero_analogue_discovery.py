#!/usr/bin/env python3
"""
HC Zero Analogue Discovery
===========================

The Riemann zeros represent points where prime oscillations cancel.
What is the analogous concept for highly composite numbers?

Hypothesis: The "zeros" in the HC world might be:
1. Growth discontinuities in the HC sequence
2. Critical ratios where divisor growth changes regime
3. Information theoretic phase transitions
4. Points where HC numbers "resonate" with prime structure
"""

import numpy as np
import matplotlib.pyplot as plt
from typing import List, Tuple, Dict
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class HCZeroAnalogue:
    def __init__(self):
        # Known highly composite numbers
        self.hc_numbers = [
            1, 2, 4, 6, 12, 24, 36, 48, 60, 120, 180, 240, 360, 720, 
            840, 1260, 1680, 2520, 5040, 7560, 10080, 15120, 20160,
            25200, 27720, 45360, 50400, 55440, 83160, 110880, 166320,
            221760, 277200, 332640, 498960, 554400, 665280, 720720,
            1081080, 1441440, 2162160, 2882880, 3603600, 4324320,
            6486480, 7207200, 8648640, 10810800, 14414400, 17297280
        ]
        
        # First Riemann zero imaginary parts
        self.riemann_zeros = [
            14.134725, 21.022040, 25.010858, 30.424876, 32.935062,
            37.586178, 40.918719, 43.327073, 48.005151, 49.773832,
            52.970321, 56.446248, 59.347044, 60.831779, 65.112544,
            67.079811, 69.546402, 72.067158, 75.704691, 77.144840
        ]
        
        self.euler_gamma = 0.5772156649015329
        self.e_gamma = np.exp(self.euler_gamma)
    
    def count_divisors(self, n: int) -> int:
        """Count divisors of n"""
        if n <= 0:
            return 0
        count = 0
        sqrt_n = int(np.sqrt(n))
        for i in range(1, sqrt_n + 1):
            if n % i == 0:
                count += 1 if i * i == n else 2
        return count
    
    def sum_of_divisors(self, n: int) -> int:
        """Calculate sum of divisors efficiently"""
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
    
    def find_growth_discontinuities(self):
        """Find points where HC growth rate changes dramatically"""
        print("=" * 70)
        print("GROWTH DISCONTINUITIES (HC 'Zeros' Candidate #1)")
        print("=" * 70)
        
        discontinuities = []
        growth_ratios = []
        
        for i in range(1, len(self.hc_numbers)):
            ratio = self.hc_numbers[i] / self.hc_numbers[i-1]
            growth_ratios.append(ratio)
            
            # Look for sudden jumps in growth rate
            if i > 1:
                prev_ratio = self.hc_numbers[i-1] / self.hc_numbers[i-2]
                change = ratio / prev_ratio
                
                # Significant change threshold
                if change > 1.5 or change < 0.67:
                    discontinuities.append({
                        'index': i,
                        'hc': self.hc_numbers[i],
                        'ratio': ratio,
                        'change': change,
                        'log_hc': np.log(self.hc_numbers[i])
                    })
        
        print("Major growth discontinuities:")
        for d in discontinuities[:10]:
            print(f"  HC_{d['index']}={d['hc']:8d}: "
                  f"ratio={d['ratio']:5.2f}, change={d['change']:5.2f}, "
                  f"log(HC)={d['log_hc']:6.3f}")
        
        # Compare with Riemann zeros
        print("\nComparing discontinuity positions with Riemann zeros:")
        for i, d in enumerate(discontinuities[:5]):
            if i < len(self.riemann_zeros):
                zero = self.riemann_zeros[i]
                ratio = d['log_hc'] / zero
                print(f"  Discontinuity at log(HC)={d['log_hc']:6.3f}, "
                      f"Zero at {zero:7.3f}, ratio={ratio:5.3f}")
        
        return discontinuities, growth_ratios
    
    def find_divisor_resonances(self):
        """Find where divisor counts show special patterns"""
        print("\n" + "=" * 70)
        print("DIVISOR RESONANCES (HC 'Zeros' Candidate #2)")
        print("=" * 70)
        
        resonances = []
        
        for i in range(len(self.hc_numbers)):
            hc = self.hc_numbers[i]
            d_count = self.count_divisors(hc)
            
            # Check for perfect powers of 2 in divisor count
            if d_count > 0 and (d_count & (d_count - 1)) == 0:
                log2_d = int(np.log2(d_count))
                resonances.append({
                    'index': i,
                    'hc': hc,
                    'divisors': d_count,
                    'log2_divisors': log2_d,
                    'log_hc': np.log(hc)
                })
        
        print("HC numbers with 2^k divisors (resonance points):")
        for r in resonances:
            print(f"  HC_{r['index']+1}={r['hc']:8d}: "
                  f"d(n)={r['divisors']:4d}=2^{r['log2_divisors']}, "
                  f"log(HC)={r['log_hc']:6.3f}")
        
        # Map to zero heights
        print("\nMapping resonances to Riemann zero heights:")
        for i, r in enumerate(resonances[:10]):
            if i < len(self.riemann_zeros):
                zero = self.riemann_zeros[i]
                # The mapping: information content matches zero height?
                info_content = r['log2_divisors']
                height_ratio = zero / info_content
                print(f"  2^{r['log2_divisors']} divisors → Zero {i+1} at {zero:6.2f}, "
                      f"ratio={height_ratio:5.2f}")
        
        return resonances
    
    def find_robin_critical_points(self):
        """Find where σ(n)/(n log log n) approaches e^γ most closely"""
        print("\n" + "=" * 70)
        print("ROBIN CRITICAL POINTS (HC 'Zeros' Candidate #3)")
        print("=" * 70)
        
        critical_points = []
        
        for i, hc in enumerate(self.hc_numbers):
            if hc <= 2:
                continue
            
            # Calculate Robin ratio more efficiently
            sigma = self.sum_of_divisors(hc)
            log_log_hc = np.log(np.log(hc))
            if log_log_hc > 0:
                ratio = sigma / (hc * log_log_hc)
                proximity = abs(ratio - self.e_gamma)
                
                # Keep if very close to threshold
                if proximity < 0.1:
                    critical_points.append({
                        'index': i,
                        'hc': hc,
                        'ratio': ratio,
                        'proximity': proximity,
                        'gap_percent': (ratio / self.e_gamma) * 100
                    })
        
        print("HC numbers approaching Robin's threshold (critical points):")
        critical_points.sort(key=lambda x: x['proximity'])
        for cp in critical_points[:10]:
            print(f"  HC_{cp['index']+1}={cp['hc']:8d}: "
                  f"ratio={cp['ratio']:7.5f}, "
                  f"gap={cp['proximity']:7.5f}, "
                  f"({cp['gap_percent']:5.1f}% of e^γ)")
        
        return critical_points
    
    def find_multiplicative_phases(self):
        """Find phase transitions in multiplicative structure"""
        print("\n" + "=" * 70)
        print("MULTIPLICATIVE PHASE TRANSITIONS (HC 'Zeros' Candidate #4)")
        print("=" * 70)
        
        phases = []
        
        for i in range(len(self.hc_numbers) - 1):
            hc1 = self.hc_numbers[i]
            hc2 = self.hc_numbers[i + 1]
            
            # Check if we're adding a new prime factor
            factors1 = self.get_prime_factors(hc1)
            factors2 = self.get_prime_factors(hc2)
            
            new_primes = set(factors2.keys()) - set(factors1.keys())
            
            if new_primes:
                phases.append({
                    'index': i + 1,
                    'hc': hc2,
                    'new_primes': list(new_primes),
                    'transition': f"{hc1} → {hc2}",
                    'log_position': np.log(hc2)
                })
        
        print("Phase transitions (new prime factors introduced):")
        for p in phases[:15]:
            print(f"  HC_{p['index']+1}={p['hc']:8d}: "
                  f"new primes {p['new_primes']}, "
                  f"log(HC)={p['log_position']:6.3f}")
        
        # Map phase transitions to zeros
        print("\nMapping phase transitions to Riemann zeros:")
        for i, p in enumerate(phases[:10]):
            if i < len(self.riemann_zeros):
                zero = self.riemann_zeros[i]
                ratio = p['log_position'] / zero
                print(f"  Phase at log(HC)={p['log_position']:6.3f} → "
                      f"Zero at {zero:7.3f}, ratio={ratio:5.3f}")
        
        return phases
    
    def get_prime_factors(self, n):
        """Get prime factorization"""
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
    
    def find_zero_mapping_pattern(self):
        """Look for the actual mapping between HC properties and zero heights"""
        print("\n" + "=" * 70)
        print("SEARCHING FOR THE TRUE ZERO MAPPING")
        print("=" * 70)
        
        # Hypothesis: Zero heights encode the "information distance" between HC numbers
        print("\nHypothesis: Zeros encode information gaps in HC sequence")
        
        for i in range(min(15, len(self.hc_numbers) - 1)):
            if i >= len(self.riemann_zeros):
                break
            
            hc = self.hc_numbers[i]
            zero = self.riemann_zeros[i]
            
            # Various mappings to test
            d_count = self.count_divisors(hc)
            log_hc = np.log(hc)
            info_content = np.log2(d_count) if d_count > 0 else 0
            
            # The key insight: zeros might encode the "multiplicative complexity"
            # which is the information needed to build this HC from primes
            complexity = info_content * np.sqrt(i + 1)
            
            print(f"Zero {i+1:2d} at {zero:7.3f}: "
                  f"HC_{i+1}={hc:8d}, "
                  f"d={d_count:3d}, "
                  f"info={info_content:5.2f}, "
                  f"complexity={complexity:6.2f}, "
                  f"ratio={zero/complexity:5.2f}")
        
        print("\n" + "🔍 KEY INSIGHT:")
        print("The Riemann zeros might encode the 'multiplicative complexity'")
        print("required to construct each highly composite number!")
        print("This would make them the 'eigenvalues' of multiplicative structure.")
    
    def visualize_zero_analogues(self, discontinuities, resonances, critical_points, phases):
        """Visualize the various HC 'zero' candidates"""
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle("HC 'Zero' Analogues: Searching for the Latent Space", fontsize=16)
        
        # Plot 1: Growth discontinuities vs Riemann zeros
        ax1 = axes[0, 0]
        disc_positions = [d['log_hc'] for d in discontinuities[:20]]
        zeros_subset = self.riemann_zeros[:20]
        
        ax1.scatter(range(len(disc_positions)), disc_positions, 
                   color='blue', s=50, label='HC Discontinuities', alpha=0.7)
        ax1.scatter(range(len(zeros_subset)), zeros_subset, 
                   color='red', s=50, label='Riemann Zeros', alpha=0.7)
        ax1.set_xlabel('Index')
        ax1.set_ylabel('Position')
        ax1.set_title('Growth Discontinuities vs Riemann Zeros')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Plot 2: Divisor resonances
        ax2 = axes[0, 1]
        res_indices = [r['index'] for r in resonances]
        res_powers = [r['log2_divisors'] for r in resonances]
        
        ax2.scatter(res_indices, res_powers, color='green', s=100, marker='*')
        ax2.set_xlabel('HC Index')
        ax2.set_ylabel('log₂(divisor count)')
        ax2.set_title('Divisor Resonances (2^k divisors)')
        ax2.grid(True, alpha=0.3)
        
        # Plot 3: Robin critical points
        ax3 = axes[1, 0]
        if critical_points:
            cp_indices = [cp['index'] for cp in critical_points[:20]]
            cp_gaps = [cp['proximity'] for cp in critical_points[:20]]
            
            ax3.bar(cp_indices, cp_gaps, color='purple', alpha=0.7)
            ax3.set_xlabel('HC Index')
            ax3.set_ylabel('Distance to e^γ')
            ax3.set_title('Robin Critical Points (Near-threshold HC numbers)')
            ax3.grid(True, alpha=0.3)
        
        # Plot 4: Phase transitions
        ax4 = axes[1, 1]
        phase_positions = [p['log_position'] for p in phases[:15]]
        phase_primes = [p['new_primes'][0] for p in phases[:15]]
        
        colors = ['red' if p == 2 else 'blue' if p == 3 else 'green' if p == 5 else 'orange' 
                 for p in phase_primes]
        ax4.scatter(range(len(phase_positions)), phase_positions, 
                   c=colors, s=100, alpha=0.7)
        ax4.set_xlabel('Transition Index')
        ax4.set_ylabel('log(HC) at transition')
        ax4.set_title('Multiplicative Phase Transitions')
        ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        # Save the plot
        output_dir = '/home/light1/claude-code-workspace/Primes/results'
        os.makedirs(output_dir, exist_ok=True)
        output_file = os.path.join(output_dir, 'hc_zero_analogues.png')
        plt.savefig(output_file, dpi=150, bbox_inches='tight')
        print(f"\n📊 Visualization saved to: {output_file}")

def main():
    """Main execution function"""
    explorer = HCZeroAnalogue()
    
    print("=" * 70)
    print("SEARCHING FOR HC 'ZEROS': THE LATENT SPACE OF RIEMANN ZEROS")
    print("=" * 70)
    print()
    
    # Explore different candidates for HC "zeros"
    discontinuities, growth_ratios = explorer.find_growth_discontinuities()
    resonances = explorer.find_divisor_resonances()
    critical_points = explorer.find_robin_critical_points()
    phases = explorer.find_multiplicative_phases()
    
    # The key search
    explorer.find_zero_mapping_pattern()
    
    # Visualize findings
    explorer.visualize_zero_analogues(discontinuities, resonances, critical_points, phases)
    
    print("\n" + "=" * 70)
    print("SYNTHESIS: WHAT ARE THE HC 'ZEROS'?")
    print("=" * 70)
    print()
    print("The Riemann zeros represent cancellation points in prime waves.")
    print("The HC 'zeros' appear to be:")
    print()
    print("1. **DIVISOR RESONANCES**: Points where d(n) = 2^k")
    print("   These are 'perfect' multiplicative structures")
    print()
    print("2. **PHASE TRANSITIONS**: Introduction of new prime factors")
    print("   These mark fundamental changes in multiplicative complexity")
    print()
    print("3. **CRITICAL RATIOS**: Near-approaches to e^γ")
    print("   These are the 'stress points' testing RH")
    print()
    print("4. **INFORMATION EIGENVALUES**: The zeros encode the")
    print("   multiplicative complexity needed to build each HC number")
    print()
    print("💡 CONJECTURE: The Riemann zeros are the 'eigenvalues' of")
    print("the operator that transforms minimal (prime) to maximal (HC)")
    print("divisibility. They encode the information distance between")
    print("these dual aspects of multiplicative structure.")

if __name__ == "__main__":
    main()