"""
Prime Counting Functions
Efficient implementations of π(x) and related functions
"""

import numpy as np
from typing import List, Dict, Tuple
import math
from functools import lru_cache
import bisect
import os
import sys
# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.fundamentals import PrimeFundamentals

class PrimeCounter:
    """Efficient prime counting with multiple algorithms."""
    
    def __init__(self):
        self.pf = PrimeFundamentals()
        self._prime_cache = {}
        self._pi_cache = {}
        
    def prime_pi(self, x: int) -> int:
        """
        π(x): Count of primes less than or equal to x.
        Uses cached sieve for reasonable values, otherwise approximation.
        """
        if x < 2:
            return 0
        
        # Check cache
        if x in self._pi_cache:
            return self._pi_cache[x]
        
        # For small values, use exact count
        if x <= 10_000_000:  # 10 million - reasonable for sieve
            primes = self.pf.sieve_of_eratosthenes(x)
            count = len(primes)
            self._pi_cache[x] = count
            return count
        
        # For larger values, use approximation with correction
        # This would need more sophisticated methods for exact count
        return self._approximate_pi(x)
    
    def prime_pi_range(self, start: int, end: int, step: int = None) -> List[Tuple[int, int]]:
        """
        Calculate π(x) for a range of values.
        Returns list of (x, π(x)) tuples.
        """
        if step is None:
            # Adaptive step size based on range
            range_size = end - start
            if range_size <= 1000:
                step = 10
            elif range_size <= 10000:
                step = 100
            else:
                step = 1000
        
        results = []
        
        # Generate all primes up to end once
        if end <= 10_000_000:
            primes = self.pf.sieve_of_eratosthenes(end)
            
            for x in range(start, end + 1, step):
                # Binary search for count
                count = bisect.bisect_right(primes, x)
                results.append((x, count))
        else:
            # Use approximations for very large numbers
            for x in range(start, end + 1, step):
                results.append((x, self.prime_pi(x)))
        
        return results
    
    def _approximate_pi(self, x: float) -> int:
        """
        Approximate π(x) using Riemann's improved formula.
        More accurate than x/ln(x).
        """
        if x < 2:
            return 0
        
        # Use Riemann's R function approximation
        # This is a simplified version - full version would use zeros of zeta
        from scipy import integrate
        
        def integrand(t):
            if t <= 1:
                return 0
            return 1 / math.log(t)
        
        # Logarithmic integral
        li, _ = integrate.quad(integrand, 2, x)
        
        # Apply simple corrections for better accuracy
        # These are empirical corrections
        if x > 1e6:
            correction = math.sqrt(x) * math.log(x) / 8 / math.pi
            li -= correction
        
        return int(li)
    
    def nth_prime(self, n: int) -> int:
        """
        Find the nth prime number.
        Uses bounds from the prime number theorem for efficiency.
        """
        if n < 1:
            raise ValueError("n must be positive")
        
        if n == 1:
            return 2
        
        # Use bounds from Rosser's theorem
        if n >= 6:
            lower = n * (math.log(n) + math.log(math.log(n)) - 1)
            upper = n * (math.log(n) + math.log(math.log(n)))
        else:
            # For small n, use exact values
            small_primes = [2, 3, 5, 7, 11, 13]
            return small_primes[n - 1]
        
        # Generate primes up to upper bound
        primes = self.pf.sieve_of_eratosthenes(int(upper) + 100)
        
        if len(primes) >= n:
            return primes[n - 1]
        else:
            # Extend search if needed
            return self._extend_prime_search(n, int(upper))
    
    def _extend_prime_search(self, n: int, start: int) -> int:
        """Extend prime search beyond initial bound."""
        count = self.prime_pi(start)
        current = start + 1
        
        while count < n:
            if self.pf.is_prime(current):
                count += 1
                if count == n:
                    return current
            current += 2 if current > 2 else 1
        
        return current
    
    def prime_density(self, x: int, window: int = 1000) -> float:
        """
        Calculate local prime density around x.
        Density = number of primes in [x-window/2, x+window/2] / window
        """
        start = max(2, x - window // 2)
        end = x + window // 2
        
        count_start = self.prime_pi(start - 1)
        count_end = self.prime_pi(end)
        
        return (count_end - count_start) / window
    
    def prime_pi_table(self, powers_of_10: int = 7) -> Dict[int, int]:
        """
        Generate table of π(10^k) for k from 1 to powers_of_10.
        Classic reference table.
        """
        table = {}
        for k in range(1, powers_of_10 + 1):
            x = 10 ** k
            table[x] = self.prime_pi(x)
            print(f"π(10^{k}) = π({x:,}) = {table[x]:,}")
        
        return table
    
    def bertrand_postulate_verification(self, n: int) -> Tuple[bool, List[int]]:
        """
        Verify Bertrand's Postulate: For n > 1, there exists at least
        one prime p such that n < p < 2n.
        
        Returns (is_valid, primes_found)
        """
        if n <= 1:
            return True, []
        
        primes_in_range = []
        for i in range(n + 1, 2 * n):
            if self.pf.is_prime(i):
                primes_in_range.append(i)
        
        return len(primes_in_range) > 0, primes_in_range
    
    def prime_races(self, limit: int, mod: int = 4) -> Dict[int, List[int]]:
        """
        Prime races: Distribution of primes by residue class.
        E.g., for mod=4: primes ≡ 1 (mod 4) vs primes ≡ 3 (mod 4)
        
        Related to Dirichlet's theorem on primes in arithmetic progressions.
        """
        primes = self.pf.sieve_of_eratosthenes(limit)
        races = {i: [] for i in range(mod) if math.gcd(i, mod) == 1}
        
        for p in primes:
            residue = p % mod
            if residue in races:
                races[residue].append(p)
        
        # Calculate cumulative leads
        print(f"\nPrime race modulo {mod} up to {limit}:")
        for residue, prime_list in races.items():
            print(f"  Primes ≡ {residue} (mod {mod}): {len(prime_list)} primes")
        
        return races


class PrimeDensityAnalyzer:
    """Analyze the density and distribution of primes."""
    
    def __init__(self):
        self.counter = PrimeCounter()
        self.pf = PrimeFundamentals()
    
    def density_function(self, x_values: List[int]) -> List[float]:
        """
        Calculate 1/ln(x) - the theoretical prime density.
        """
        densities = []
        for x in x_values:
            if x > 1:
                densities.append(1 / math.log(x))
            else:
                densities.append(0)
        return densities
    
    def empirical_density(self, x_values: List[int], window: int = 1000) -> List[float]:
        """
        Calculate empirical prime density for each x value.
        """
        densities = []
        for x in x_values:
            density = self.counter.prime_density(x, window)
            densities.append(density)
        return densities
    
    def gap_statistics(self, limit: int) -> Dict:
        """
        Comprehensive statistics on prime gaps up to limit.
        """
        gaps = self.pf.prime_gaps(limit)
        
        if not gaps:
            return {}
        
        stats = {
            'count': len(gaps),
            'mean': np.mean(gaps),
            'median': np.median(gaps),
            'std': np.std(gaps),
            'min': min(gaps),
            'max': max(gaps),
            'unique_gaps': len(set(gaps)),
            'gap_frequency': {}
        }
        
        # Count frequency of each gap size
        for gap in gaps:
            stats['gap_frequency'][gap] = stats['gap_frequency'].get(gap, 0) + 1
        
        return stats


# Example usage
if __name__ == "__main__":
    counter = PrimeCounter()
    analyzer = PrimeDensityAnalyzer()
    
    print("=== PRIME COUNTING FUNCTION π(x) ===")
    test_values = [10, 100, 1000, 10000, 100000]
    for x in test_values:
        count = counter.prime_pi(x)
        print(f"π({x:,}) = {count:,}")
    
    print("\n=== PRIME NUMBER THEOREM CHECK ===")
    for x in [100, 1000, 10000, 100000]:
        actual = counter.prime_pi(x)
        approx = x / math.log(x)
        error_pct = abs(actual - approx) / actual * 100
        print(f"x={x:,}: actual={actual}, x/ln(x)={approx:.1f}, error={error_pct:.2f}%")
    
    print("\n=== NTH PRIME ===")
    for n in [10, 100, 1000]:
        prime = counter.nth_prime(n)
        print(f"The {n}th prime is {prime}")
    
    print("\n=== BERTRAND'S POSTULATE ===")
    for n in [10, 25, 100]:
        valid, primes = counter.bertrand_postulate_verification(n)
        print(f"n={n}: Found {len(primes)} primes between {n} and {2*n}")
        if primes[:5]:
            print(f"  First few: {primes[:5]}")
    
    print("\n=== PRIME RACES (mod 4) ===")
    counter.prime_races(1000, mod=4)