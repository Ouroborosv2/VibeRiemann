"""
Fundamental Prime Number Concepts
Section 4: The Bedrock - Basic algorithms and proofs
"""

import numpy as np
from typing import List, Set, Tuple, Optional
import math
from functools import lru_cache
import pickle
import os

class PrimeFundamentals:
    """Core algorithms for prime number computation and exploration."""
    
    def __init__(self, cache_dir: str = "data/primes"):
        """Initialize with optional caching directory."""
        self.cache_dir = cache_dir
        if not os.path.exists(cache_dir):
            os.makedirs(cache_dir, exist_ok=True)
        self._prime_cache = {}
    
    def sieve_of_eratosthenes(self, limit: int) -> List[int]:
        """
        Classic Sieve of Eratosthenes - finds all primes up to limit.
        
        Time Complexity: O(n log log n)
        Space Complexity: O(n)
        
        The ancient algorithm, still one of the most efficient for finding
        all primes up to a reasonable limit.
        """
        if limit < 2:
            return []
        
        # Check cache first
        cache_file = os.path.join(self.cache_dir, f"primes_up_to_{limit}.pkl")
        if os.path.exists(cache_file):
            with open(cache_file, 'rb') as f:
                return pickle.load(f)
        
        # Initialize sieve array
        is_prime = np.ones(limit + 1, dtype=bool)
        is_prime[0] = is_prime[1] = False
        
        # Sieve process
        for i in range(2, int(math.sqrt(limit)) + 1):
            if is_prime[i]:
                # Mark all multiples of i as composite
                is_prime[i*i:limit+1:i] = False
        
        # Extract prime numbers
        primes = np.where(is_prime)[0].tolist()
        
        # Cache result for future use
        with open(cache_file, 'wb') as f:
            pickle.dump(primes, f)
        
        return primes
    
    def segmented_sieve(self, low: int, high: int) -> List[int]:
        """
        Segmented Sieve for finding primes in a range [low, high].
        Memory efficient for large ranges.
        
        Useful for finding primes in specific intervals without
        computing all smaller primes.
        """
        # Find all primes up to sqrt(high)
        limit = int(math.sqrt(high)) + 1
        base_primes = self.sieve_of_eratosthenes(limit)
        
        # Initialize range array
        size = high - low + 1
        is_prime = np.ones(size, dtype=bool)
        
        # Mark composites in range
        for prime in base_primes:
            # Find first multiple of prime in range
            start = max(prime * prime, low + (prime - low % prime) % prime)
            
            # Mark all multiples in range
            for j in range(start, high + 1, prime):
                is_prime[j - low] = False
        
        # Handle edge case for low = 1
        if low == 1:
            is_prime[0] = False
        
        # Extract primes in range
        primes = [low + i for i in range(size) if is_prime[i]]
        return primes
    
    def is_prime(self, n: int) -> bool:
        """
        Optimized primality test using trial division.
        For very large numbers, consider Miller-Rabin test.
        """
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        
        # Check odd divisors up to sqrt(n)
        for i in range(3, int(math.sqrt(n)) + 1, 2):
            if n % i == 0:
                return False
        return True
    
    def miller_rabin(self, n: int, k: int = 5) -> bool:
        """
        Miller-Rabin probabilistic primality test.
        More efficient for very large numbers.
        
        k: number of rounds (higher k = more accurate)
        """
        if n < 2:
            return False
        if n == 2 or n == 3:
            return True
        if n % 2 == 0:
            return False
        
        # Write n-1 as 2^r * d
        r, d = 0, n - 1
        while d % 2 == 0:
            r += 1
            d //= 2
        
        # Witness loop
        import random
        for _ in range(k):
            a = random.randrange(2, n - 1)
            x = pow(a, d, n)
            
            if x == 1 or x == n - 1:
                continue
            
            for _ in range(r - 1):
                x = pow(x, 2, n)
                if x == n - 1:
                    break
            else:
                return False
        
        return True
    
    def euclids_proof_demonstration(self, primes: List[int]) -> Tuple[int, List[int]]:
        """
        Demonstrates Euclid's proof that there are infinitely many primes.
        
        Given a finite list of primes, constructs a number that either:
        1. Is prime itself (not in the list), or
        2. Has a prime factor not in the list
        
        This proves there must always be more primes than any finite list.
        """
        if not primes:
            return 2, [2]
        
        # Euclid's construction: multiply all primes and add 1
        product = 1
        for p in primes:
            product *= p
        
        euclid_number = product + 1
        
        # Find prime factors of the Euclid number
        factors = self.prime_factorization(euclid_number)
        new_primes = [f for f in factors.keys() if f not in primes]
        
        print(f"Given primes: {primes}")
        print(f"Product: {product}")
        print(f"Euclid's number: {euclid_number}")
        print(f"Prime factorization: {factors}")
        print(f"New prime(s) found: {new_primes}")
        
        return euclid_number, new_primes
    
    def prime_factorization(self, n: int) -> dict:
        """
        Returns prime factorization as {prime: exponent} dictionary.
        """
        if n < 2:
            return {}
        
        factors = {}
        
        # Handle 2 separately
        while n % 2 == 0:
            factors[2] = factors.get(2, 0) + 1
            n //= 2
        
        # Check odd factors
        i = 3
        while i * i <= n:
            while n % i == 0:
                factors[i] = factors.get(i, 0) + 1
                n //= i
            i += 2
        
        # If n is still > 1, it's prime
        if n > 1:
            factors[n] = factors.get(n, 0) + 1
        
        return factors
    
    def next_prime(self, n: int) -> int:
        """Find the next prime after n."""
        candidate = n + 1 if n % 2 == 0 else n + 2
        while not self.is_prime(candidate):
            candidate += 2 if candidate > 2 else 1
        return candidate
    
    def twin_primes(self, limit: int) -> List[Tuple[int, int]]:
        """
        Find all twin prime pairs up to limit.
        Twin primes are pairs of primes that differ by 2 (like 11, 13).
        """
        primes = self.sieve_of_eratosthenes(limit)
        prime_set = set(primes)
        twins = []
        
        for p in primes:
            if p + 2 in prime_set:
                twins.append((p, p + 2))
        
        return twins
    
    def prime_gaps(self, limit: int) -> List[int]:
        """
        Calculate gaps between consecutive primes up to limit.
        Useful for understanding prime distribution.
        """
        primes = self.sieve_of_eratosthenes(limit)
        if len(primes) < 2:
            return []
        
        gaps = [primes[i+1] - primes[i] for i in range(len(primes) - 1)]
        return gaps
    
    def ulam_spiral_coordinates(self, limit: int) -> List[Tuple[int, int, bool]]:
        """
        Generate coordinates for Ulam spiral visualization.
        Returns list of (x, y, is_prime) tuples.
        """
        coords = []
        x, y = 0, 0
        dx, dy = 0, -1
        
        for i in range(1, limit + 1):
            coords.append((x, y, self.is_prime(i)))
            
            # Spiral logic
            if x == y or (x < 0 and x == -y) or (x > 0 and x == 1 - y):
                dx, dy = -dy, dx
            x, y = x + dx, y + dy
        
        return coords


# Example usage and demonstrations
if __name__ == "__main__":
    # Initialize the fundamentals calculator
    pf = PrimeFundamentals()
    
    print("=== SIEVE OF ERATOSTHENES ===")
    primes_100 = pf.sieve_of_eratosthenes(100)
    print(f"Primes up to 100: {primes_100}")
    print(f"Count: {len(primes_100)}")
    
    print("\n=== EUCLID'S INFINITY PROOF ===")
    # Demonstrate with first few primes
    first_primes = [2, 3, 5, 7]
    pf.euclids_proof_demonstration(first_primes)
    
    print("\n=== TWIN PRIMES ===")
    twins = pf.twin_primes(100)
    print(f"Twin prime pairs up to 100: {twins[:10]}...")
    
    print("\n=== PRIME GAPS ===")
    gaps = pf.prime_gaps(100)
    print(f"First 20 gaps between primes: {gaps[:20]}")
    print(f"Maximum gap in first 25 primes: {max(gaps[:25])}")