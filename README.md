# Prime Numbers: Journey to the Riemann Hypothesis

A computational framework for exploring the distribution of prime numbers, from fundamental concepts to the Riemann Hypothesis.

## Project Structure

```
Primes/
├── core/                   # Core computational modules
│   ├── fundamentals.py    # Sieve, primality tests, Euclid's proof
│   ├── counting.py        # Prime counting functions π(x)
│   ├── approximations.py  # Historical approximations (Gauss, Legendre)
│   ├── zeta.py           # Riemann zeta function
│   └── cache.py          # Prime caching for performance
├── analysis/             # Analysis and comparison tools
│   ├── errors.py         # Error analysis between approximations
│   ├── patterns.py       # Prime gap analysis, twin primes, etc.
│   └── statistics.py     # Statistical analysis of distributions
├── visualizations/       # Plotting and visualization tools
│   ├── plots.py         # Matplotlib/Plotly visualizations
│   ├── interactive.py   # Interactive exploration tools
│   └── manim_primes.py  # Manim animations (optional)
├── notebooks/           # Educational Jupyter notebooks
│   ├── 01_fundamentals.ipynb
│   ├── 02_early_approximations.ipynb
│   ├── 03_prime_number_theorem.ipynb
│   └── 04_riemann_hypothesis.ipynb
└── data/               # Cached computations
    └── primes/         # Pre-computed prime lists
```

## Learning Path

### Section 4: Fundamentals (Start Here)
- Sieve of Eratosthenes implementation
- Euclid's infinity proof
- Basic prime properties

### Section 3: Early Approximations
- Gauss's logarithmic integral Li(x)
- Legendre's formula
- Comparison of early attempts

### Section 2: Prime Number Theorem
- Precise π(x) counting
- Asymptotic behavior
- Error term analysis

### Section 1: Riemann Hypothesis
- Zeta function computation
- Critical line and zeros
- Connection to prime distribution

## System Requirements

- Python 3.10+
- RTX 4090 GPU (for large computations)
- 16GB+ RAM recommended

## Quick Start

```python
from core.fundamentals import sieve_of_eratosthenes
from core.counting import prime_pi
from core.approximations import logarithmic_integral

# Generate primes up to 1 million
primes = sieve_of_eratosthenes(1_000_000)

# Count primes up to x
x = 100_000
actual_count = prime_pi(x)
approximation = logarithmic_integral(x)
error = abs(actual_count - approximation)
```

## Key Features

- **High Performance**: Optimized algorithms leveraging GPU when beneficial
- **Educational Focus**: Clear implementations with explanations
- **Interactive Exploration**: Tools for experimenting with parameters
- **Historical Context**: Understanding the evolution of prime theory
- **Modern Techniques**: Including computational approaches to the Riemann Hypothesis

## Goals

1. Build intuition about prime distribution
2. Understand historical development of prime number theory
3. Explore computational approaches to unsolved problems
4. Create tools for personal mathematical exploration