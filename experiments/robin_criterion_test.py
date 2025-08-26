#!/usr/bin/env python3
"""
Robin's Criterion Test for Riemann Hypothesis
=============================================

Robin (1984) proved: RH ⇔ σ(n)/(n log log n) < e^γ for all n > 5040

where:
- σ(n) is the sum of divisors of n
- γ is the Euler-Mascheroni constant (≈ 0.5772156649)
- RH is the Riemann Hypothesis

This script tests Robin's criterion on highly composite numbers,
which are the key test cases according to Nicolas and others.
"""

import numpy as np
import matplotlib.pyplot as plt
from typing import List, Tuple, Dict
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.fundamentals import PrimeFundamentals

class RobinCriterionTest:
    def __init__(self):
        self.euler_gamma = 0.5772156649015329
        self.e_gamma = np.exp(self.euler_gamma)
        self.critical_threshold = 5040
        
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
    
    def count_divisors(self, n: int) -> int:
        """Count the number of divisors of n"""
        if n <= 0:
            return 0
        
        count = 0
        sqrt_n = int(np.sqrt(n))
        
        for i in range(1, sqrt_n + 1):
            if n % i == 0:
                count += 1
                if i != n // i:
                    count += 1
        
        return count
    
    def robin_ratio(self, n: int) -> float:
        """Calculate σ(n)/(n log log n)"""
        if n <= 2:
            return float('inf')
        
        sigma_n = self.sum_of_divisors(n)
        log_log_n = np.log(np.log(n))
        
        if log_log_n <= 0:
            return float('inf')
        
        return sigma_n / (n * log_log_n)
    
    def is_highly_composite(self, n: int, prev_max_divisors: int) -> Tuple[bool, int]:
        """Check if n is highly composite"""
        divisor_count = self.count_divisors(n)
        is_hc = divisor_count > prev_max_divisors
        new_max = max(divisor_count, prev_max_divisors)
        return is_hc, new_max
    
    def generate_highly_composite(self, limit: int) -> List[int]:
        """Generate highly composite numbers up to limit"""
        hc_numbers = [1, 2, 4, 6]  # Start with known HC numbers
        max_divisors = 4
        
        # Extended list of known HC numbers for efficiency
        known_hc = [1, 2, 4, 6, 12, 24, 36, 48, 60, 120, 180, 240, 360, 720, 
                    840, 1260, 1680, 2520, 5040, 7560, 10080, 15120, 20160,
                    25200, 27720, 45360, 50400, 55440, 83160, 110880, 166320,
                    221760, 277200, 332640, 498960, 554400, 665280, 720720,
                    1081080, 1441440, 2162160, 2882880, 3603600, 4324320,
                    6486480, 7207200, 8648640, 10810800]
        
        # Use known values up to their limit
        hc_numbers = [n for n in known_hc if n <= limit]
        
        if hc_numbers:
            max_divisors = self.count_divisors(hc_numbers[-1])
        
        # Don't search beyond known values for efficiency
        # (The search space is too large and HC numbers are very sparse)
        
        return hc_numbers
    
    def test_robin_criterion(self, numbers: List[int]) -> Dict:
        """Test Robin's criterion on a list of numbers"""
        results = {
            'passed': True,
            'violations': [],
            'max_ratio': 0,
            'max_ratio_n': 0,
            'tested_count': 0,
            'ratios': []
        }
        
        for n in numbers:
            if n <= self.critical_threshold:
                continue
            
            ratio = self.robin_ratio(n)
            results['tested_count'] += 1
            results['ratios'].append((n, ratio))
            
            if ratio > results['max_ratio']:
                results['max_ratio'] = ratio
                results['max_ratio_n'] = n
            
            if ratio >= self.e_gamma:
                results['passed'] = False
                results['violations'].append((n, ratio))
                print(f"⚠️ VIOLATION at n={n}: {ratio:.6f} >= e^γ = {self.e_gamma:.6f}")
        
        return results
    
    def analyze_hc_numbers(self, limit: int = 100000):
        """Analyze highly composite numbers with Robin's criterion"""
        print("=" * 70)
        print("ROBIN'S CRITERION TEST FOR HIGHLY COMPOSITE NUMBERS")
        print("=" * 70)
        print(f"Testing: σ(n)/(n log log n) < e^γ for n > {self.critical_threshold}")
        print(f"e^γ = {self.e_gamma:.10f}")
        print()
        
        # Generate highly composite numbers
        print(f"Generating highly composite numbers up to {limit}...")
        hc_numbers = self.generate_highly_composite(limit)
        print(f"Found {len(hc_numbers)} highly composite numbers")
        print()
        
        # Test Robin's criterion
        print("Testing Robin's criterion...")
        results = self.test_robin_criterion(hc_numbers)
        
        print("\n" + "=" * 70)
        print("RESULTS")
        print("=" * 70)
        
        if results['passed']:
            print("✓ Robin's criterion PASSED for all highly composite numbers")
            print(f"  (Consistent with Riemann Hypothesis being TRUE)")
        else:
            print("✗ Robin's criterion FAILED")
            print(f"  Found {len(results['violations'])} violations")
            print("  (Would disprove Riemann Hypothesis!)")
        
        print(f"\nNumbers tested (n > {self.critical_threshold}): {results['tested_count']}")
        print(f"Maximum ratio: {results['max_ratio']:.10f} at n={results['max_ratio_n']}")
        print(f"Threshold e^γ: {self.e_gamma:.10f}")
        print(f"Gap to threshold: {self.e_gamma - results['max_ratio']:.10f}")
        
        # Show closest approaches to the threshold
        if results['ratios']:
            sorted_ratios = sorted(results['ratios'], key=lambda x: x[1], reverse=True)
            print("\nClosest approaches to e^γ:")
            for i, (n, ratio) in enumerate(sorted_ratios[:5]):
                gap = self.e_gamma - ratio
                percent = (ratio / self.e_gamma) * 100
                print(f"  {i+1}. n={n:6d}: ratio={ratio:.8f} ({percent:.2f}% of threshold, gap={gap:.8f})")
        
        return results, hc_numbers
    
    def visualize_robin_criterion(self, results: Dict, hc_numbers: List[int]):
        """Create visualizations of Robin's criterion"""
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle("Robin's Criterion Analysis for Highly Composite Numbers", fontsize=16)
        
        # Filter for n > 5040
        valid_hc = [n for n in hc_numbers if n > self.critical_threshold]
        ratios = [self.robin_ratio(n) for n in valid_hc]
        
        # Plot 1: Robin ratio vs n
        ax1 = axes[0, 0]
        ax1.plot(valid_hc, ratios, 'b-', linewidth=2, label='σ(n)/(n log log n)')
        ax1.axhline(y=self.e_gamma, color='r', linestyle='--', linewidth=2, label=f'e^γ = {self.e_gamma:.4f}')
        ax1.set_xlabel('n (highly composite)')
        ax1.set_ylabel('Robin Ratio')
        ax1.set_title('Robin Ratio for HC Numbers')
        ax1.set_xscale('log')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Plot 2: Gap to threshold
        ax2 = axes[0, 1]
        gaps = [self.e_gamma - r for r in ratios]
        ax2.plot(valid_hc, gaps, 'g-', linewidth=2)
        ax2.axhline(y=0, color='r', linestyle='--', linewidth=1)
        ax2.set_xlabel('n (highly composite)')
        ax2.set_ylabel('e^γ - ratio(n)')
        ax2.set_title('Gap to Threshold (positive = RH holds)')
        ax2.set_xscale('log')
        ax2.grid(True, alpha=0.3)
        
        # Plot 3: Ratio as percentage of threshold
        ax3 = axes[1, 0]
        percentages = [(r / self.e_gamma) * 100 for r in ratios]
        ax3.plot(valid_hc, percentages, 'purple', linewidth=2)
        ax3.axhline(y=100, color='r', linestyle='--', linewidth=2, label='100% (threshold)')
        ax3.set_xlabel('n (highly composite)')
        ax3.set_ylabel('Percentage of e^γ')
        ax3.set_title('Ratio as Percentage of Threshold')
        ax3.set_xscale('log')
        ax3.legend()
        ax3.grid(True, alpha=0.3)
        
        # Plot 4: Distribution of ratios
        ax4 = axes[1, 1]
        ax4.hist(ratios, bins=30, color='skyblue', edgecolor='black', alpha=0.7)
        ax4.axvline(x=self.e_gamma, color='r', linestyle='--', linewidth=2, label=f'e^γ = {self.e_gamma:.4f}')
        ax4.set_xlabel('Robin Ratio')
        ax4.set_ylabel('Count')
        ax4.set_title('Distribution of Robin Ratios')
        ax4.legend()
        ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        # Save the plot
        output_dir = '/home/light1/claude-code-workspace/Primes/results'
        os.makedirs(output_dir, exist_ok=True)
        output_file = os.path.join(output_dir, 'robin_criterion_analysis.png')
        plt.savefig(output_file, dpi=150, bbox_inches='tight')
        print(f"\n📊 Visualization saved to: {output_file}")
        
        # plt.show()  # Skip interactive display
    
    def test_specific_numbers(self):
        """Test Robin's criterion on specific important numbers"""
        print("\n" + "=" * 70)
        print("TESTING SPECIFIC IMPORTANT NUMBERS")
        print("=" * 70)
        
        # Test the critical threshold itself
        test_numbers = [
            5040,  # The threshold (should be excluded from criterion)
            5041,  # Just above threshold
            7560,  # Next HC after 5040
            10080, # Large HC number
            720720, # Larger HC number (product of first 7 primes factorial)
        ]
        
        for n in test_numbers:
            ratio = self.robin_ratio(n)
            sigma = self.sum_of_divisors(n)
            divisors = self.count_divisors(n)
            gap = self.e_gamma - ratio
            if n <= self.critical_threshold:
                status = "N/A (≤ 5040)"
            else:
                status = "✓ PASS" if ratio < self.e_gamma else "✗ FAIL"
            
            print(f"\nn = {n}")
            print(f"  σ(n) = {sigma}")
            print(f"  d(n) = {divisors} divisors")
            print(f"  Ratio = {ratio:.10f}")
            print(f"  e^γ   = {self.e_gamma:.10f}")
            print(f"  Gap   = {gap:.10f}")
            print(f"  Status: {status}")

def main():
    """Main execution function"""
    tester = RobinCriterionTest()
    
    # Test specific numbers
    tester.test_specific_numbers()
    
    # Analyze HC numbers up to a limit
    results, hc_numbers = tester.analyze_hc_numbers(limit=50000)
    
    # Visualize results
    tester.visualize_robin_criterion(results, hc_numbers)
    
    # Final summary
    print("\n" + "=" * 70)
    print("IMPLICATIONS FOR RIEMANN HYPOTHESIS")
    print("=" * 70)
    
    if results['passed']:
        print("✓ All highly composite numbers satisfy Robin's criterion")
        print("✓ This is consistent with the Riemann Hypothesis being TRUE")
        print("\nNote: HC numbers are the critical test cases because:")
        print("  1. They have maximal divisor sums relative to their size")
        print("  2. Nicolas proved if RH fails, the first counterexample is HC")
        print("  3. They represent the 'stress test' for Robin's inequality")
    else:
        print("✗ Found violations of Robin's criterion!")
        print("✗ This would DISPROVE the Riemann Hypothesis")
        print("\n⚠️ Please verify these results - this would be major news!")

if __name__ == "__main__":
    main()