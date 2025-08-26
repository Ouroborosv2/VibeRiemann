#!/usr/bin/env python3
"""
Custom Prime Approximation Formulas
====================================
Create and test your own approximation formulas!
"""

import sys
sys.path.append('../..')

import numpy as np
import matplotlib.pyplot as plt
from core.fundamentals import PrimeFundamentals
from core.counting import PrimeCounter
from core.approximations import PrimeApproximations

pf = PrimeFundamentals()
counter = PrimeCounter()
approx = PrimeApproximations()

class CustomApproximations:
    """Your custom approximation formulas."""
    
    @staticmethod
    def hybrid_approximation(x, alpha=0.7):
        """
        Weighted combination of Li(x) and x/ln(x).
        Hypothesis: Can we find an optimal weight?
        """
        if x <= 1:
            return 0
        li = approx.logarithmic_integral(x)
        simple = x / np.log(x)
        return alpha * li + (1 - alpha) * simple
    
    @staticmethod
    def oscillating_correction(x):
        """
        Add an oscillating term to Li(x).
        Hypothesis: Can we model the error oscillation simply?
        """
        if x <= 1:
            return 0
        li = approx.logarithmic_integral(x)
        # Add a simple oscillating term
        oscillation = np.sqrt(x) * np.sin(np.log(x))
        return li - oscillation
    
    @staticmethod
    def power_adjusted(x, power=0.99):
        """
        What if we slightly adjust the power in x/ln(x)?
        """
        if x <= 1:
            return 0
        return x / (np.log(x) ** power)
    
    @staticmethod
    def logarithmic_offset(x, offset=2.5):
        """
        Li(x) but starting integration from a different point.
        """
        if x <= offset:
            return 0
        from scipy import integrate
        
        def integrand(t):
            return 1 / np.log(t) if t > 1 else 0
        
        result, _ = integrate.quad(integrand, offset, x)
        return result
    
    @staticmethod
    def machine_learned_approximation(x):
        """
        A formula 'discovered' by parameter fitting.
        (These are made-up coefficients for demonstration)
        """
        if x <= 1:
            return 0
        
        # Fictitious ML-derived formula
        term1 = x / (np.log(x) - 1.045)
        term2 = np.sqrt(x) / (np.log(x) ** 1.5)
        term3 = np.log(np.log(x)) * 2.3
        
        return term1 + term2 - term3

def test_custom_approximations():
    """Test all custom approximations against real data."""
    
    print("TESTING CUSTOM APPROXIMATION FORMULAS")
    print("="*60)
    
    custom = CustomApproximations()
    
    # Test points
    test_values = [100, 500, 1000, 5000, 10000, 50000]
    
    # Collect results
    results = {
        'x': test_values,
        'actual': [],
        'li': [],
        'hybrid': [],
        'oscillating': [],
        'power': [],
        'offset': [],
        'ml': []
    }
    
    print(f"{'x':<10} {'π(x)':<10} {'Li(x) err':<12} {'Best custom':<15} {'Winner'}")
    print("-"*60)
    
    for x in test_values:
        actual = counter.prime_pi(x)
        results['actual'].append(actual)
        
        # Standard Li(x)
        li = approx.logarithmic_integral(x)
        li_error = abs(li - actual)
        results['li'].append(li)
        
        # Custom approximations
        hybrid = custom.hybrid_approximation(x, alpha=0.75)
        results['hybrid'].append(hybrid)
        
        oscillating = custom.oscillating_correction(x)
        results['oscillating'].append(oscillating)
        
        power = custom.power_adjusted(x, power=1.02)
        results['power'].append(power)
        
        offset = custom.logarithmic_offset(x, offset=2.0)
        results['offset'].append(offset)
        
        ml = custom.machine_learned_approximation(x)
        results['ml'].append(ml)
        
        # Find best custom approximation
        custom_errors = {
            'hybrid': abs(hybrid - actual),
            'oscillating': abs(oscillating - actual),
            'power': abs(power - actual),
            'offset': abs(offset - actual),
            'ml': abs(ml - actual)
        }
        
        best_name = min(custom_errors, key=custom_errors.get)
        best_error = custom_errors[best_name]
        
        winner = "Li(x)" if li_error < best_error else best_name
        
        print(f"{x:<10} {actual:<10} {li_error:<12.1f} "
              f"{best_name}:{best_error:<8.1f} {winner}")
    
    return results

def optimize_hybrid_parameter():
    """Find the optimal mixing parameter for hybrid approximation."""
    
    print("\n\nOPTIMIZING HYBRID PARAMETER")
    print("="*60)
    
    custom = CustomApproximations()
    
    # Test different alpha values
    alphas = np.linspace(0, 1, 21)
    test_x = [100, 1000, 10000]
    
    print("Finding optimal α for hybrid approximation:")
    print("hybrid(x) = α * Li(x) + (1-α) * x/ln(x)")
    print()
    
    best_alphas = {}
    
    for x in test_x:
        actual = counter.prime_pi(x)
        errors = []
        
        for alpha in alphas:
            approx_value = custom.hybrid_approximation(x, alpha)
            error = abs(approx_value - actual)
            errors.append(error)
        
        min_error_idx = np.argmin(errors)
        best_alpha = alphas[min_error_idx]
        best_error = errors[min_error_idx]
        
        best_alphas[x] = best_alpha
        
        print(f"x = {x:,}:")
        print(f"  Optimal α = {best_alpha:.2f}")
        print(f"  Error = {best_error:.2f}")
        
        # Compare to pure Li(x) (α=1)
        li_error = abs(approx.logarithmic_integral(x) - actual)
        improvement = (li_error - best_error) / li_error * 100
        print(f"  Improvement over Li(x): {improvement:.1f}%")
    
    return best_alphas

def create_formula_by_regression():
    """
    Use actual data to create a regression-based formula.
    """
    print("\n\nCREATING FORMULA BY REGRESSION")
    print("="*60)
    
    # Collect training data
    x_train = [10, 20, 50, 100, 200, 500, 1000, 2000, 5000]
    y_train = [counter.prime_pi(x) for x in x_train]
    
    # Create features
    features = []
    for x in x_train:
        if x > 1:
            features.append([
                x / np.log(x),                    # Basic PNT
                x / (np.log(x) ** 2),             # Higher order
                np.sqrt(x),                        # Sqrt term
                x / (np.log(x) - 1),              # Legendre-like
                np.log(np.log(x)) if x > 2 else 0 # Log-log term
            ])
    
    features = np.array(features)
    y_train = np.array(y_train)
    
    # Simple linear regression (using numpy)
    # Add bias term
    features_with_bias = np.column_stack([np.ones(len(features)), features])
    
    # Solve normal equation: w = (X^T X)^(-1) X^T y
    weights = np.linalg.lstsq(features_with_bias, y_train, rcond=None)[0]
    
    print("Regression formula discovered:")
    print(f"π(x) ≈ {weights[0]:.2f}", end="")
    terms = ['x/ln(x)', 'x/ln²(x)', '√x', 'x/(ln(x)-1)', 'ln(ln(x))']
    for i, (w, term) in enumerate(zip(weights[1:], terms)):
        if w >= 0:
            print(f" + {w:.4f}*{term}", end="")
        else:
            print(f" - {abs(w):.4f}*{term}", end="")
    print()
    
    # Test on new data
    print("\nTesting on new values:")
    test_x = [3000, 7000, 10000, 15000]
    
    print(f"{'x':<10} {'Actual':<10} {'Predicted':<12} {'Error':<10}")
    print("-"*42)
    
    for x in test_x:
        actual = counter.prime_pi(x)
        
        # Predict using our formula
        if x > 2:
            features_test = [
                1,  # Bias
                x / np.log(x),
                x / (np.log(x) ** 2),
                np.sqrt(x),
                x / (np.log(x) - 1),
                np.log(np.log(x))
            ]
            predicted = np.dot(weights, features_test)
            error = abs(predicted - actual)
            
            print(f"{x:<10} {actual:<10} {predicted:<12.1f} {error:<10.1f}")
    
    return weights

def plot_approximation_comparison(results):
    """Visualize how different approximations perform."""
    
    plt.figure(figsize=(14, 8))
    
    # Plot 1: Absolute values
    plt.subplot(2, 2, 1)
    x = results['x']
    plt.plot(x, results['actual'], 'ko-', label='π(x) actual', linewidth=2)
    plt.plot(x, results['li'], 'r--', label='Li(x)', alpha=0.7)
    plt.plot(x, results['hybrid'], 'b--', label='Hybrid', alpha=0.7)
    plt.plot(x, results['oscillating'], 'g--', label='Oscillating', alpha=0.7)
    plt.xlabel('x')
    plt.ylabel('Prime count')
    plt.title('Approximation Comparison')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Plot 2: Relative errors
    plt.subplot(2, 2, 2)
    actual = np.array(results['actual'])
    
    for key in ['li', 'hybrid', 'oscillating', 'power']:
        if key in results:
            values = np.array(results[key])
            rel_errors = (values - actual) / actual * 100
            plt.plot(x, rel_errors, 'o-', label=key, alpha=0.7)
    
    plt.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
    plt.xlabel('x')
    plt.ylabel('Relative error (%)')
    plt.title('Relative Errors')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Plot 3: Error evolution
    plt.subplot(2, 2, 3)
    li_errors = [abs(l - a) for l, a in zip(results['li'], results['actual'])]
    hybrid_errors = [abs(h - a) for h, a in zip(results['hybrid'], results['actual'])]
    
    plt.semilogy(x, li_errors, 'r-', label='Li(x) error', linewidth=2)
    plt.semilogy(x, hybrid_errors, 'b-', label='Hybrid error', linewidth=2)
    plt.xlabel('x')
    plt.ylabel('Absolute error (log scale)')
    plt.title('Error Growth')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Plot 4: Summary text
    plt.subplot(2, 2, 4)
    plt.axis('off')
    
    summary = """
    Key Findings:
    
    • Hybrid approximations can outperform Li(x)
      for specific ranges
    
    • Oscillating corrections sometimes help
      but are hard to tune
    
    • Power adjustments show promise
    
    • Machine learning can discover
      useful coefficient combinations
    
    • No single formula wins everywhere -
      different ranges need different approaches
    """
    
    plt.text(0.1, 0.5, summary, fontsize=11, verticalalignment='center')
    
    plt.suptitle('Custom Approximation Formula Analysis', fontsize=14, fontweight='bold')
    plt.tight_layout()
    
    import os
    os.makedirs('results', exist_ok=True)
    plt.savefig('results/custom_approximations.png', dpi=100, bbox_inches='tight')
    print("\nPlot saved to results/custom_approximations.png")

if __name__ == "__main__":
    print("🧪 CUSTOM APPROXIMATION FORMULA LAB")
    print("="*60)
    
    # Test custom approximations
    results = test_custom_approximations()
    
    # Optimize parameters
    best_alphas = optimize_hybrid_parameter()
    
    # Create formula by regression
    weights = create_formula_by_regression()
    
    # Visualize
    plot_approximation_comparison(results)
    
    print("\n" + "="*60)
    print("EXPERIMENT CONCLUSIONS:")
    print("-"*60)
    print("1. Hybrid formulas can beat Li(x) in specific ranges")
    print("2. Optimal parameters vary with x")
    print("3. Regression can discover effective combinations")
    print("4. Simple oscillating terms are hard to tune")
    print("5. The 'best' formula depends on your x range!")
    print("\n💡 Try creating your own formula in the CustomApproximations class!")