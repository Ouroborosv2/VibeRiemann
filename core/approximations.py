"""
Historical Prime Approximations
Section 3: Early attempts by Gauss, Legendre, and others
"""

import math
import numpy as np
from typing import List, Tuple, Dict, Callable
from scipy import integrate, special
from functools import lru_cache

class PrimeApproximations:
    """
    Historical approximations for the prime counting function π(x).
    These represent humanity's journey toward understanding prime distribution.
    """
    
    def __init__(self):
        self.approximations = {
            'naive': self.naive_approximation,
            'legendre': self.legendre_approximation,
            'gauss_li': self.logarithmic_integral,
            'gauss_simple': self.gauss_simple,
            'riemann_r': self.riemann_r_function,
            'improved_li': self.logarithmic_integral_offset
        }
    
    def naive_approximation(self, x: float) -> float:
        """
        Simplest approximation: π(x) ≈ x/ln(x)
        
        This is the basic form of the Prime Number Theorem.
        Asymptotically correct but not very accurate for small x.
        """
        if x <= 1:
            return 0
        return x / math.log(x)
    
    def legendre_approximation(self, x: float, B: float = 1.08366) -> float:
        """
        Legendre's approximation (1798):
        π(x) ≈ x / (ln(x) - B)
        
        B is Legendre's constant, originally estimated as 1.08366.
        This was one of the first improvements over x/ln(x).
        """
        if x <= 1:
            return 0
        denominator = math.log(x) - B
        if denominator <= 0:
            return x  # Fallback for very small x
        return x / denominator
    
    @lru_cache(maxsize=128)
    def logarithmic_integral(self, x: float) -> float:
        """
        Gauss's Logarithmic Integral Li(x):
        Li(x) = ∫[2 to x] 1/ln(t) dt
        
        This is Gauss's famous approximation, discovered when he was 15.
        It remains one of the best simple approximations for π(x).
        """
        if x <= 2:
            return 0
        
        # Use scipy's exponential integral for efficiency
        # Li(x) = li(x) - li(2), where li is the logarithmic integral
        try:
            # For x > 2, we can use the relationship with Ei
            result = special.expi(math.log(x)) - special.expi(math.log(2))
            return result
        except:
            # Fallback to numerical integration
            def integrand(t):
                if t <= 1:
                    return 0
                return 1 / math.log(t)
            
            result, _ = integrate.quad(integrand, 2, x)
            return result
    
    def logarithmic_integral_offset(self, x: float) -> float:
        """
        Improved logarithmic integral: Li(x) - Li(√x)/2
        
        This includes a correction term that accounts for some
        systematic bias in the basic Li(x).
        """
        if x <= 2:
            return 0
        
        li_x = self.logarithmic_integral(x)
        li_sqrt = self.logarithmic_integral(math.sqrt(x))
        
        return li_x - li_sqrt / 2
    
    def gauss_simple(self, x: float) -> float:
        """
        Gauss's simpler approximation using natural logarithm.
        π(x) ≈ x/ln(x) * (1 + 1/ln(x) + 2/ln²(x))
        
        This is an asymptotic expansion that's more accurate than x/ln(x).
        """
        if x <= 1:
            return 0
        
        ln_x = math.log(x)
        if ln_x <= 0:
            return 0
        
        # Asymptotic series
        term1 = x / ln_x
        term2 = term1 * (1 / ln_x)
        term3 = term1 * (2 / (ln_x ** 2))
        
        return term1 + term2 + term3
    
    def riemann_r_function(self, x: float, terms: int = 20) -> float:
        """
        Riemann's R function - the most sophisticated classical approximation.
        R(x) = Σ μ(n)/n * Li(x^(1/n))
        
        Where μ is the Möbius function.
        This gives the best approximation before considering zeta zeros.
        """
        if x <= 2:
            return 0
        
        # Möbius function values (simplified for first few terms)
        mobius = {1: 1, 2: -1, 3: -1, 4: 0, 5: -1, 6: 1, 7: -1, 8: 0,
                  9: 0, 10: 1, 11: -1, 12: 0, 13: -1, 14: 1, 15: 1}
        
        result = 0
        for n in range(1, min(terms + 1, 16)):
            if n in mobius and mobius[n] != 0:
                x_root = x ** (1 / n)
                if x_root > 2:
                    result += mobius[n] / n * self.logarithmic_integral(x_root)
        
        return result
    
    def meissel_lehmer(self, x: int) -> float:
        """
        Meissel-Lehmer formula - a combinatorial approach.
        This is how π(x) is computed exactly for large x in practice.
        (Simplified version for demonstration)
        """
        if x < 2:
            return 0
        
        # This is a simplified demonstration
        # Full implementation requires sophisticated sieving
        a = int(x ** (1/3))
        result = self.logarithmic_integral(x)
        
        # Apply corrections (simplified)
        correction = math.sqrt(x) / math.log(x)
        return result - correction / 2
    
    def compare_approximations(self, x: float, actual: int = None) -> Dict[str, Dict]:
        """
        Compare all approximations at a given value of x.
        Returns dictionary with approximation values and errors.
        """
        results = {}
        
        for name, func in self.approximations.items():
            value = func(x)
            result = {'value': value}
            
            if actual is not None:
                result['error'] = value - actual
                result['relative_error'] = abs(value - actual) / actual if actual > 0 else 0
                result['percent_error'] = result['relative_error'] * 100
            
            results[name] = result
        
        return results
    
    def error_analysis(self, x_values: List[float], actual_values: List[int]) -> Dict:
        """
        Analyze error patterns across different approximations.
        """
        errors = {name: [] for name in self.approximations.keys()}
        
        for x, actual in zip(x_values, actual_values):
            comparisons = self.compare_approximations(x, actual)
            for name, data in comparisons.items():
                errors[name].append(data.get('error', 0))
        
        # Calculate statistics
        stats = {}
        for name, error_list in errors.items():
            stats[name] = {
                'mean_error': np.mean(error_list),
                'std_error': np.std(error_list),
                'max_error': max(error_list, key=abs),
                'mean_absolute_error': np.mean(np.abs(error_list))
            }
        
        return stats


class HistoricalContext:
    """
    Historical context and evolution of prime approximations.
    """
    
    @staticmethod
    def timeline():
        """
        Historical timeline of prime number approximations.
        """
        timeline = [
            (1792, "Gauss", "At age 15, discovers Li(x) by studying prime tables"),
            (1798, "Legendre", "Publishes π(x) ≈ x/(ln(x) - 1.08366)"),
            (1849, "Gauss", "Letter to Encke reveals his Li(x) approximation"),
            (1859, "Riemann", "Introduces zeta function approach"),
            (1896, "Hadamard & de la Vallée Poussin", "Prove Prime Number Theorem"),
            (1949, "Selberg & Erdős", "Elementary proof of PNT")
        ]
        
        return timeline
    
    @staticmethod
    def gauss_story():
        """
        The story of Gauss's discovery.
        """
        return """
        In 1792, at age 15, Carl Friedrich Gauss received a book of logarithms
        that included a table of primes up to 1,000,000. He spent his free time
        counting primes in blocks of 1,000 and noticed that the density of primes
        near x seemed to be approximately 1/ln(x).
        
        This led him to conjecture that:
        π(x) ≈ ∫[2 to x] 1/ln(t) dt
        
        This integral, now called Li(x) or the logarithmic integral, remained
        his private discovery for over 50 years until revealed in a letter to
        astronomer Johann Franz Encke in 1849.
        
        Remarkably, this teenage insight remains one of the best simple
        approximations for the prime counting function.
        """
    
    @staticmethod
    def legendre_constant_evolution():
        """
        Evolution of Legendre's constant B.
        """
        constants = [
            (1798, "Legendre", 1.08366, "Original estimate"),
            (1810, "Legendre", 1.0, "Revised estimate"),
            (1849, "Chebyshev", "Between 0.92 and 1.11", "Proved bounds"),
            (1962, "Modern", 1.0, "Asymptotic value as x→∞")
        ]
        return constants


# Demonstration
if __name__ == "__main__":
    approx = PrimeApproximations()
    context = HistoricalContext()
    
    print("=== HISTORICAL TIMELINE ===")
    for year, person, event in context.timeline():
        print(f"{year}: {person} - {event}")
    
    print("\n=== GAUSS'S STORY ===")
    print(context.gauss_story())
    
    print("\n=== APPROXIMATION COMPARISON ===")
    # Test values with known π(x)
    test_cases = [
        (100, 25),
        (1000, 168),
        (10000, 1229),
        (100000, 9592),
        (1000000, 78498)
    ]
    
    for x, actual in test_cases:
        print(f"\nx = {x:,}, actual π(x) = {actual:,}")
        comparisons = approx.compare_approximations(x, actual)
        
        # Sort by error
        sorted_approx = sorted(comparisons.items(), 
                              key=lambda item: abs(item[1].get('error', float('inf'))))
        
        for name, data in sorted_approx:
            value = data['value']
            error = data.get('error', 0)
            pct = data.get('percent_error', 0)
            print(f"  {name:15s}: {value:12.2f} (error: {error:+8.2f}, {pct:5.2f}%)")
    
    print("\n=== LOGARITHMIC INTEGRAL COMPUTATION ===")
    for x in [10, 100, 1000, 10000, 100000]:
        li = approx.logarithmic_integral(x)
        simple = approx.naive_approximation(x)
        print(f"Li({x:6,}) = {li:10.2f}, x/ln(x) = {simple:10.2f}, difference = {li-simple:+.2f}")