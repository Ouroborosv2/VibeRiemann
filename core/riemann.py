"""
Riemann Zeta Function and Related Computations
Building up to the Riemann Hypothesis
"""

import numpy as np
import math
import cmath
from typing import List, Tuple, Dict
from scipy import special
import mpmath
from functools import lru_cache

# Set precision for mpmath
mpmath.mp.dps = 50  # 50 decimal places precision

class RiemannZeta:
    """
    Implementation of the Riemann Zeta function and related concepts.
    This builds up to understanding the Riemann Hypothesis.
    """
    
    def __init__(self):
        self.known_zeros = [
            14.134725141734693790,
            21.022039638771554993,
            25.010857580145688763,
            30.424876125859513210,
            32.935061587739189691,
            37.586178158825671257,
            40.918719012147495187,
            43.327073280914999519,
            48.005150881167159727,
            49.773832477672302181,
        ]
    
    def zeta_real(self, s: float) -> float:
        """
        Riemann zeta function for real s > 1.
        ζ(s) = Σ(1/n^s) for n=1 to infinity
        
        For s > 1, this converges directly.
        """
        if s <= 1:
            # Use analytic continuation for s <= 1
            return float(mpmath.zeta(s))
        
        # Direct summation for s > 1 (truncated for efficiency)
        result = 0
        for n in range(1, 10000):
            result += 1 / (n ** s)
            # Check convergence
            if n > 100 and 1 / (n ** s) < 1e-10:
                break
        
        return result
    
    def zeta_complex(self, s: complex) -> complex:
        """
        Riemann zeta function for complex s.
        Uses mpmath for accurate computation.
        """
        return complex(mpmath.zeta(complex(s)))
    
    def eta_function(self, s: complex) -> complex:
        """
        Dirichlet eta function: η(s) = (1 - 2^(1-s)) * ζ(s)
        Alternative representation that converges better.
        """
        if s.real > 0:
            # Alternating zeta function
            result = 0
            for n in range(1, 1000):
                result += (-1)**(n-1) / (n ** s)
                if abs(1 / (n ** s)) < 1e-10:
                    break
            return result
        else:
            # Use mpmath for s with real part <= 0
            return complex(mpmath.altzeta(complex(s)))
    
    def xi_function(self, s: complex) -> complex:
        """
        Riemann's xi function - symmetric about Re(s) = 1/2.
        ξ(s) = 1/2 * s * (s-1) * π^(-s/2) * Γ(s/2) * ζ(s)
        
        This function has the same zeros as zeta but is entire.
        """
        if s == 0 or s == 1:
            return 0
        
        # Components of xi function
        prefactor = 0.5 * s * (s - 1)
        pi_term = cmath.pi ** (-s/2)
        gamma_term = complex(mpmath.gamma(s/2))
        zeta_term = self.zeta_complex(s)
        
        return prefactor * pi_term * gamma_term * zeta_term
    
    def functional_equation_check(self, s: complex) -> Tuple[complex, complex]:
        """
        Verify the functional equation:
        ζ(s) = 2^s * π^(s-1) * sin(πs/2) * Γ(1-s) * ζ(1-s)
        
        This connects values on both sides of the critical strip.
        """
        left = self.zeta_complex(s)
        
        # Right side of functional equation
        two_term = 2 ** s
        pi_term = cmath.pi ** (s - 1)
        sin_term = cmath.sin(cmath.pi * s / 2)
        gamma_term = complex(mpmath.gamma(1 - s))
        zeta_term = self.zeta_complex(1 - s)
        
        right = two_term * pi_term * sin_term * gamma_term * zeta_term
        
        return left, right
    
    def find_zeros_on_critical_line(self, t_start: float, t_end: float, 
                                   num_points: int = 1000) -> List[float]:
        """
        Search for zeros on the critical line Re(s) = 1/2.
        Returns imaginary parts where |ζ(1/2 + it)| is minimal.
        """
        t_values = np.linspace(t_start, t_end, num_points)
        zeros = []
        
        for i in range(len(t_values) - 1):
            t1, t2 = t_values[i], t_values[i + 1]
            z1 = abs(self.zeta_complex(0.5 + 1j * t1))
            z2 = abs(self.zeta_complex(0.5 + 1j * t2))
            
            # Look for sign change or minimum
            if i > 0:
                z0 = abs(self.zeta_complex(0.5 + 1j * t_values[i-1]))
                if z1 < z0 and z1 < z2 and z1 < 0.5:  # Local minimum
                    # Refine using bisection
                    refined = self._refine_zero(t_values[i-1], t_values[i+1])
                    if refined:
                        zeros.append(refined)
        
        return zeros
    
    def _refine_zero(self, t_low: float, t_high: float, 
                    tolerance: float = 1e-6) -> float:
        """Refine zero location using bisection."""
        for _ in range(50):  # Maximum iterations
            t_mid = (t_low + t_high) / 2
            z_mid = abs(self.zeta_complex(0.5 + 1j * t_mid))
            
            if z_mid < tolerance:
                return t_mid
            
            z_low = abs(self.zeta_complex(0.5 + 1j * t_low))
            z_high = abs(self.zeta_complex(0.5 + 1j * t_high))
            
            if z_low < z_high:
                t_high = t_mid
            else:
                t_low = t_mid
            
            if abs(t_high - t_low) < tolerance:
                return t_mid
        
        return None
    
    def compute_error_term_contribution(self, x: float, 
                                       num_zeros: int = 10) -> Dict:
        """
        Show how zeros contribute to the error term in prime counting.
        
        The explicit formula shows:
        π(x) ≈ Li(x) - Σ[ρ] Li(x^ρ)
        
        where ρ are the zeros of the zeta function.
        """
        from core.approximations import PrimeApproximations
        approx = PrimeApproximations()
        
        # Main term
        main_term = approx.logarithmic_integral(x)
        
        # Contributions from zeros (simplified - using known zeros)
        zero_contributions = []
        total_correction = 0
        
        for t in self.known_zeros[:num_zeros]:
            # Zero at 1/2 + it
            rho = 0.5 + 1j * t
            
            # Li(x^ρ) contribution (real part)
            contribution = 2 * (x ** 0.5) * np.cos(t * np.log(x)) / np.log(x)
            zero_contributions.append({
                't': t,
                'contribution': contribution
            })
            total_correction += contribution
        
        return {
            'main_term': main_term,
            'zero_contributions': zero_contributions,
            'total_correction': total_correction,
            'corrected_estimate': main_term - total_correction
        }
    
    def prime_counting_with_zeros(self, x_values: List[float], 
                                 num_zeros: int = 5) -> Dict:
        """
        Calculate prime counting approximation including zero corrections.
        Shows how adding more zeros improves the approximation.
        """
        from core.approximations import PrimeApproximations
        from core.counting import PrimeCounter
        
        approx = PrimeApproximations()
        counter = PrimeCounter()
        
        results = {}
        
        for x in x_values:
            # Actual count
            actual = counter.prime_pi(int(x))
            
            # Li(x) approximation
            li = approx.logarithmic_integral(x)
            
            # Add corrections from zeros
            corrections = {}
            cumulative = li
            
            for n in range(1, num_zeros + 1):
                correction = self.compute_error_term_contribution(x, n)
                corrected = correction['corrected_estimate']
                corrections[f'{n}_zeros'] = {
                    'estimate': corrected,
                    'error': abs(corrected - actual)
                }
            
            results[x] = {
                'actual': actual,
                'li': li,
                'li_error': abs(li - actual),
                'corrections': corrections
            }
        
        return results


class RiemannVisualizationData:
    """
    Generate data specifically for visualizing Riemann Hypothesis concepts.
    """
    
    def __init__(self):
        self.zeta = RiemannZeta()
    
    def critical_strip_data(self, real_range: Tuple[float, float] = (0, 1),
                           imag_range: Tuple[float, float] = (0, 50),
                           resolution: int = 100) -> Dict:
        """
        Generate data for visualizing the critical strip 0 < Re(s) < 1.
        """
        reals = np.linspace(real_range[0], real_range[1], resolution)
        imags = np.linspace(imag_range[0], imag_range[1], resolution)
        
        # Calculate zeta values
        data = {
            'real_axis': reals,
            'imag_axis': imags,
            'critical_line': [],
            'grid_values': []
        }
        
        # Values along critical line
        for t in imags:
            s = 0.5 + 1j * t
            data['critical_line'].append({
                't': t,
                'zeta': self.zeta.zeta_complex(s),
                'abs': abs(self.zeta.zeta_complex(s))
            })
        
        # Sample grid points
        for real in reals[::10]:  # Sample every 10th for efficiency
            row = []
            for imag in imags[::10]:
                s = real + 1j * imag
                row.append(abs(self.zeta.zeta_complex(s)))
            data['grid_values'].append(row)
        
        return data
    
    def error_oscillation_data(self, max_x: float = 10000, 
                              num_points: int = 100) -> Dict:
        """
        Generate data showing how the error π(x) - Li(x) oscillates.
        """
        from core.approximations import PrimeApproximations
        from core.counting import PrimeCounter
        
        approx = PrimeApproximations()
        counter = PrimeCounter()
        
        x_values = np.logspace(1, np.log10(max_x), num_points)
        
        data = {
            'x': [],
            'actual': [],
            'li': [],
            'error': [],
            'relative_error': [],
            'log_error': []
        }
        
        for x in x_values:
            x_int = int(x)
            actual = counter.prime_pi(x_int)
            li = approx.logarithmic_integral(x)
            error = li - actual
            
            data['x'].append(x)
            data['actual'].append(actual)
            data['li'].append(li)
            data['error'].append(error)
            data['relative_error'].append(error / actual if actual > 0 else 0)
            data['log_error'].append(error / np.sqrt(x) if x > 0 else 0)
        
        return data
    
    def zero_contribution_animation_data(self, x: float = 1000,
                                        max_zeros: int = 10) -> List[Dict]:
        """
        Generate data for animating how each zero contributes to the error term.
        """
        frames = []
        
        for num_zeros in range(0, max_zeros + 1):
            contribution = self.zeta.compute_error_term_contribution(x, num_zeros)
            frames.append({
                'num_zeros': num_zeros,
                'estimate': contribution['corrected_estimate'],
                'contributions': contribution['zero_contributions']
            })
        
        return frames
    
    def mobius_transform_data(self, max_n: int = 100) -> Dict:
        """
        Generate Möbius function values for Riemann's R function.
        """
        def mobius(n):
            """Möbius function μ(n)"""
            if n == 1:
                return 1
            
            # Prime factorization
            factors = []
            temp = n
            d = 2
            while d * d <= temp:
                exp = 0
                while temp % d == 0:
                    exp += 1
                    temp //= d
                if exp > 0:
                    factors.append((d, exp))
                d += 1
            if temp > 1:
                factors.append((temp, 1))
            
            # Check for square factors
            for _, exp in factors:
                if exp > 1:
                    return 0
            
            # (-1)^k where k is number of prime factors
            return (-1) ** len(factors)
        
        data = {
            'n': list(range(1, max_n + 1)),
            'mobius': [mobius(n) for n in range(1, max_n + 1)]
        }
        
        return data


# Example usage and demonstrations
if __name__ == "__main__":
    zeta = RiemannZeta()
    viz_data = RiemannVisualizationData()
    
    print("=== RIEMANN ZETA FUNCTION ===")
    print("-" * 40)
    
    # Test zeta function at various points
    test_points = [2, 3, 4, 0.5 + 14.134725j, 0.5 + 21.022040j]
    
    for s in test_points:
        z = zeta.zeta_complex(s)
        print(f"ζ({s}) = {z}")
        if isinstance(s, complex) and s.real == 0.5:
            print(f"  |ζ({s})| = {abs(z):.10f} (should be near 0)")
    
    print("\n=== FUNCTIONAL EQUATION CHECK ===")
    print("-" * 40)
    s = 2 + 3j
    left, right = zeta.functional_equation_check(s)
    print(f"s = {s}")
    print(f"ζ(s) = {left}")
    print(f"Functional equation RHS = {right}")
    print(f"Difference: {abs(left - right):.2e}")
    
    print("\n=== ERROR TERM CONTRIBUTIONS ===")
    print("-" * 40)
    x = 1000
    contribution = zeta.compute_error_term_contribution(x, 5)
    print(f"For x = {x}:")
    print(f"Li(x) ≈ {contribution['main_term']:.2f}")
    print(f"Correction from first 5 zeros: {contribution['total_correction']:.2f}")
    print(f"Corrected estimate: {contribution['corrected_estimate']:.2f}")
    
    print("\n=== ZEROS ON CRITICAL LINE ===")
    print("-" * 40)
    print("First 10 known zeros (imaginary parts):")
    for i, t in enumerate(zeta.known_zeros, 1):
        print(f"  {i:2d}. t = {t:.10f}")
    
    print("\n=== OSCILLATION PATTERN ===")
    print("-" * 40)
    print("The error π(x) - Li(x) oscillates based on these zeros.")
    print("Each zero contributes a term ~ x^(1/2) * cos(t * ln(x))")
    print("This creates the complex oscillation pattern we observe.")