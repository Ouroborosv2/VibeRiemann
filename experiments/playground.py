#!/usr/bin/env python3
"""
PLAYGROUND - Quick Testing Space
=================================
Use this for rapid experimentation and testing ideas.
No structure required - just play!
"""

import sys
sys.path.append('..')

import numpy as np
import matplotlib.pyplot as plt
from core.fundamentals import PrimeFundamentals
from core.counting import PrimeCounter
from core.approximations import PrimeApproximations

# Quick access to everything
pf = PrimeFundamentals()
counter = PrimeCounter()
approx = PrimeApproximations()

print("🧪 Prime Playground Ready!")
print("="*50)

# ============================================
# YOUR EXPERIMENTS GO HERE
# ============================================

# Quick test: How many primes end in each digit?
print("\n📊 Quick Experiment: Last digit distribution of primes < 1000")
print("-"*40)

primes = pf.sieve_of_eratosthenes(1000)
last_digits = {}

for p in primes:
    last = p % 10
    last_digits[last] = last_digits.get(last, 0) + 1

print("Last digit distribution:")
for digit in sorted(last_digits.keys()):
    count = last_digits[digit]
    pct = count / len(primes) * 100
    bar = "█" * int(pct / 2)
    print(f"  {digit}: {count:3d} ({pct:5.1f}%) {bar}")

# ============================================

# Try something with gaps
print("\n📊 Maximum prime gap by range:")
print("-"*40)

for power in range(2, 6):
    limit = 10 ** power
    gaps = pf.prime_gaps(limit)
    if gaps:
        max_gap = max(gaps)
        avg_gap = np.mean(gaps)
        print(f"  Up to 10^{power}: max gap = {max_gap}, avg = {avg_gap:.1f}")

# ============================================

# Test an idea: Do primes "bunch up" in certain regions?
print("\n🔬 Testing: Prime density in windows")
print("-"*40)

def local_prime_density(start, end):
    """Count primes in a specific range."""
    primes = pf.segmented_sieve(start, end)
    return len(primes) / (end - start)

# Check density in different regions
regions = [
    (100, 200),
    (1000, 1100),
    (10000, 10100),
    (50000, 50100),
]

for start, end in regions:
    density = local_prime_density(start, end)
    expected = 1 / np.log((start + end) / 2)  # Theoretical density
    ratio = density / expected
    print(f"  [{start:,}-{end:,}]: {density:.3f} (expected: {expected:.3f}, ratio: {ratio:.2f})")

# ============================================

# Quick formula test
print("\n⚗️ Testing: Custom approximation idea")
print("-"*40)

def my_approximation(x):
    """What if we average two approximations?"""
    li = approx.logarithmic_integral(x)
    simple = approx.naive_approximation(x)
    # Weighted average - more weight to Li(x)
    return 0.7 * li + 0.3 * simple

test_values = [100, 1000, 10000]
for x in test_values:
    actual = counter.prime_pi(x)
    my_approx = my_approximation(x)
    li = approx.logarithmic_integral(x)
    
    my_error = abs(my_approx - actual)
    li_error = abs(li - actual)
    
    better = "✓" if my_error < li_error else "✗"
    print(f"  x={x:,}: My error={my_error:.1f}, Li error={li_error:.1f} {better}")

# ============================================
# ADD YOUR OWN QUICK TESTS HERE!
# ============================================

print("\n" + "="*50)
print("💡 Tips:")
print("  - Use pf.sieve_of_eratosthenes(n) for primes up to n")
print("  - Use counter.prime_pi(x) to count primes")
print("  - Use approx.[method](x) for approximations")
print("  - Just write code and see what happens!")
print("\n🚀 Happy experimenting!")