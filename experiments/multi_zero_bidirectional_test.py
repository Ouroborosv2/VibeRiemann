#!/usr/bin/env python3
"""
Multi-Zero Bidirectional Test with Extended HC
===============================================

Testing the bidirectional constraint at multiple Riemann zero heights
and with HC numbers up to 1 million to see if the σ=0.5 minimum
becomes even sharper with increased sparsity.
"""

import numpy as np
import matplotlib.pyplot as plt
import math
import time

def sieve_of_eratosthenes(limit):
    """Efficient prime sieve"""
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(math.sqrt(limit)) + 1):
        if sieve[i]:
            for j in range(i*i, limit + 1, i):
                sieve[j] = False
    return [i for i in range(2, limit + 1) if sieve[i]]

def divisor_count_fast(n):
    """Optimized divisor counting"""
    if n == 0: return 0
    count = 1
    temp = n
    
    # Count factors of 2
    exp = 0
    while temp % 2 == 0:
        temp //= 2
        exp += 1
    if exp > 0:
        count *= (exp + 1)
    
    # Count odd factors
    i = 3
    while i * i <= temp:
        exp = 0
        while temp % i == 0:
            temp //= i
            exp += 1
        if exp > 0:
            count *= (exp + 1)
        i += 2
    
    if temp > 1:
        count *= 2
        
    return count

def generate_hc_numbers_optimized(limit):
    """Generate HC numbers with progress tracking"""
    print(f"Generating HC numbers up to {limit:,}...")
    hc = []
    max_d = 0
    
    # Check every 10% for progress
    checkpoint = limit // 10
    
    for n in range(1, limit + 1):
        if n % checkpoint == 0:
            print(f"  Progress: {n:,} / {limit:,} ({100*n//limit}%)")
        
        d_n = divisor_count_fast(n)
        if d_n > max_d:
            max_d = d_n
            hc.append(n)
    
    return hc

class MultiZeroBidirectionalTest:
    def __init__(self, prime_limit=100000, hc_limit=1000000):
        print(f"Initializing with prime_limit={prime_limit:,}, hc_limit={hc_limit:,}")
        
        start = time.time()
        self.primes = sieve_of_eratosthenes(prime_limit)
        print(f"Generated {len(self.primes):,} primes in {time.time()-start:.2f}s")
        
        start = time.time()
        self.hc_numbers = generate_hc_numbers_optimized(hc_limit)
        print(f"Generated {len(self.hc_numbers)} HC numbers in {time.time()-start:.2f}s")
        
        self.hc_divisors = [divisor_count_fast(h) for h in self.hc_numbers]
        
        # Known Riemann zero heights
        self.zero_heights = [
            14.134725, 21.022040, 25.010858, 30.424876, 32.935062,
            37.586178, 40.918719, 43.327073, 48.005151, 49.773832
        ]
        
        print(f"\nDataset: {len(self.primes):,} primes, {len(self.hc_numbers)} HC numbers")
        print(f"Sparsity ratio: {len(self.primes)/len(self.hc_numbers):.1f}:1")
        print("Largest HC:", self.hc_numbers[-1] if self.hc_numbers else "N/A")
    
    def compute_constraint(self, s: complex, n_prime_terms=500, n_hc_terms=None) -> dict:
        """Compute all three constraints at once"""
        if n_hc_terms is None:
            n_hc_terms = len(self.hc_numbers)
        
        sigma = s.real
        results = {}
        
        # 1. Functional symmetry: |ζ(s)·ζ*(1-s)| = |ζ(1-s)·ζ*(s)|
        try:
            # Forward product
            zeta_s = 1.0
            for p in self.primes[:n_prime_terms]:
                term = 1.0 - p**(-s)
                if abs(term) > 1e-10:
                    zeta_s *= 1.0 / term
            
            zeta_star_1ms = 1.0
            for i in range(min(n_hc_terms, len(self.hc_numbers))):
                h = self.hc_numbers[i]
                d_h = self.hc_divisors[i]
                term = d_h * h**(-(1-s))
                if abs(term) < 1e6:  # Avoid overflow
                    zeta_star_1ms *= (1.0 + term)
            
            # Reflected product
            zeta_1ms = 1.0
            for p in self.primes[:n_prime_terms]:
                term = 1.0 - p**(-(1-s))
                if abs(term) > 1e-10:
                    zeta_1ms *= 1.0 / term
            
            zeta_star_s = 1.0
            for i in range(min(n_hc_terms, len(self.hc_numbers))):
                h = self.hc_numbers[i]
                d_h = self.hc_divisors[i]
                term = d_h * h**(-s)
                if abs(term) < 1e6:
                    zeta_star_s *= (1.0 + term)
            
            forward = abs(zeta_s * zeta_star_1ms)
            reflected = abs(zeta_1ms * zeta_star_s)
            
            if forward > 0 and reflected > 0:
                results['functional'] = abs(np.log(forward) - np.log(reflected))
            else:
                results['functional'] = abs(forward - reflected)
        except:
            results['functional'] = 1e10
        
        # 2. Information balance
        I_forward = sum(np.log(p) / p**sigma for p in self.primes[:n_prime_terms])
        I_backward = sum(np.log(self.hc_divisors[i]) / self.hc_numbers[i]**(1-sigma) 
                        for i in range(min(n_hc_terms, len(self.hc_numbers))))
        results['information'] = abs(I_forward - I_backward)
        
        # 3. Multiplicative duality
        W_prime = sum(np.log(p) / p**sigma for p in self.primes[:n_prime_terms])
        W_hc = sum(np.log(d) * d / h**(1-sigma) 
                  for d, h in zip(self.hc_divisors[:n_hc_terms], self.hc_numbers[:n_hc_terms]))
        results['duality'] = abs(W_prime - W_hc)
        
        # Combined (normalized)
        if results['functional'] < 1e9:
            results['total'] = (results['functional'] + 
                              results['information']/1000 + 
                              results['duality']/10000)
        else:
            results['total'] = 1e10
            
        return results
    
    def test_at_zero(self, t, sigma_range=(0.3, 0.7), n_points=41):
        """Test constraints at a specific zero height"""
        sigma_values = np.linspace(sigma_range[0], sigma_range[1], n_points)
        results = []
        
        for sigma in sigma_values:
            s = complex(sigma, t)
            constraints = self.compute_constraint(s)
            results.append(constraints)
        
        # Find minimum
        total_values = [r['total'] for r in results]
        min_idx = np.argmin(total_values)
        min_sigma = sigma_values[min_idx]
        
        # Calculate sharpness
        if 0 < min_idx < len(sigma_values) - 1:
            left = total_values[min_idx - 1]
            center = total_values[min_idx]
            right = total_values[min_idx + 1]
            sharpness = (left + right) / (2 * center) if center > 0 else 0
        else:
            sharpness = 0
        
        return {
            'sigma_values': sigma_values,
            'results': results,
            'min_sigma': min_sigma,
            'min_value': total_values[min_idx],
            'sharpness': sharpness
        }
    
    def test_multiple_zeros(self, n_zeros=5):
        """Test at multiple zero heights"""
        print("\n" + "=" * 70)
        print("TESTING AT MULTIPLE RIEMANN ZERO HEIGHTS")
        print("=" * 70)
        
        all_results = []
        
        for i in range(min(n_zeros, len(self.zero_heights))):
            t = self.zero_heights[i]
            print(f"\nZero #{i+1} at t = {t:.6f}:")
            
            test_result = self.test_at_zero(t)
            all_results.append(test_result)
            
            print(f"  Minimum at σ = {test_result['min_sigma']:.4f}")
            print(f"  Minimum value = {test_result['min_value']:.6f}")
            print(f"  Sharpness = {test_result['sharpness']:.2f}x")
            
            # Show values near 0.5
            sigma_vals = test_result['sigma_values']
            idx_050 = np.argmin(np.abs(sigma_vals - 0.5))
            if idx_050 >= 0:
                r = test_result['results'][idx_050]
                print(f"  At σ=0.500: func={r['functional']:.4f}, "
                      f"info={r['information']:.1f}, dual={r['duality']:.1f}")
        
        return all_results
    
    def visualize_results(self, all_results):
        """Visualize results across multiple zeros"""
        n_zeros = len(all_results)
        fig, axes = plt.subplots(2, 3, figsize=(15, 10))
        fig.suptitle(f'Bidirectional Constraints at Multiple Zeros\n'
                    f'{len(self.primes):,} primes, {len(self.hc_numbers)} HC numbers', 
                    fontsize=14)
        
        # Plot constraints for each zero
        for i in range(min(5, n_zeros)):
            ax = axes[i//3, i%3]
            
            sigma_vals = all_results[i]['sigma_values']
            total_vals = [r['total'] for r in all_results[i]['results']]
            
            ax.plot(sigma_vals, total_vals, 'b-', linewidth=2)
            ax.axvline(x=0.5, color='r', linestyle='--', alpha=0.5, label='σ=0.5')
            ax.axvline(x=all_results[i]['min_sigma'], color='g', linestyle='--', 
                      alpha=0.5, label=f"min={all_results[i]['min_sigma']:.3f}")
            
            ax.set_xlabel('σ')
            ax.set_ylabel('Total Constraint')
            ax.set_title(f'Zero #{i+1} at t={self.zero_heights[i]:.3f}\n'
                        f'Sharpness={all_results[i]["sharpness"]:.2f}x')
            ax.legend(fontsize=8)
            ax.grid(True, alpha=0.3)
        
        # Summary plot
        ax = axes[1, 2]
        min_sigmas = [r['min_sigma'] for r in all_results]
        sharpnesses = [r['sharpness'] for r in all_results]
        
        ax.scatter(range(1, len(min_sigmas)+1), min_sigmas, s=100, c='blue', label='Min σ')
        ax.axhline(y=0.5, color='r', linestyle='--', alpha=0.5, label='σ=0.5')
        
        # Add sharpness as text
        for i, (ms, sh) in enumerate(zip(min_sigmas, sharpnesses)):
            ax.text(i+1, ms+0.01, f'{sh:.1f}x', ha='center', fontsize=8)
        
        ax.set_xlabel('Zero Number')
        ax.set_ylabel('σ at Minimum')
        ax.set_title('Minimum Positions Across Zeros')
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('/home/light1/claude-code-workspace/Primes/results/multi_zero_bidirectional.png', dpi=150)
        print("\n📊 Visualization saved")
    
    def test_robin_constraint(self):
        """Add Robin's criterion as a fourth constraint"""
        print("\n" + "=" * 70)
        print("ROBIN'S CRITERION AS ADDITIONAL CONSTRAINT")
        print("=" * 70)
        
        e_gamma = np.exp(0.5772156649)
        violations = 0
        max_ratio = 0
        
        for h in self.hc_numbers:
            if h > 5040:
                # Calculate σ(h) efficiently
                sigma_h = sum(d for d in range(1, int(np.sqrt(h))+1) if h % d == 0)
                sigma_h = 2 * sigma_h - int(np.sqrt(h))**2 if int(np.sqrt(h))**2 == h else 2 * sigma_h
                
                ratio = sigma_h / (h * np.log(np.log(h)))
                if ratio > max_ratio:
                    max_ratio = ratio
                
                if ratio >= e_gamma:
                    violations += 1
        
        print(f"HC numbers > 5040: {sum(1 for h in self.hc_numbers if h > 5040)}")
        print(f"Robin violations: {violations}")
        print(f"Max ratio: {max_ratio:.6f} / e^γ = {e_gamma:.6f}")
        print(f"Gap to threshold: {e_gamma - max_ratio:.6f}")

# Run the analysis
tester = MultiZeroBidirectionalTest(prime_limit=100000, hc_limit=1000000)
all_results = tester.test_multiple_zeros()
tester.visualize_results(all_results)
tester.test_robin_constraint()