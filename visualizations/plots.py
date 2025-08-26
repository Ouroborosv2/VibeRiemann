"""
Visualization tools for prime number exploration.
Using matplotlib and plotly for interactive exploration.
"""

import matplotlib.pyplot as plt
import numpy as np
from typing import List, Dict, Tuple, Optional
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import math

class PrimeVisualizer:
    """Create various visualizations of prime distributions and approximations."""
    
    def __init__(self, figsize=(12, 8)):
        self.figsize = figsize
        plt.style.use('seaborn-v0_8-darkgrid')
    
    def plot_prime_counting_comparison(self, x_values: List[int], 
                                      actual: List[int],
                                      approximations: Dict[str, List[float]],
                                      title: str = "Prime Counting Function and Approximations"):
        """
        Compare π(x) with various approximations.
        """
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=self.figsize)
        
        # Main plot: π(x) and approximations
        ax1.plot(x_values, actual, 'k-', linewidth=2, label='π(x) (actual)')
        
        colors = ['b', 'r', 'g', 'm', 'c', 'y']
        for i, (name, values) in enumerate(approximations.items()):
            ax1.plot(x_values, values, colors[i % len(colors)] + '--', 
                    linewidth=1.5, label=name)
        
        ax1.set_xlabel('x')
        ax1.set_ylabel('Prime count')
        ax1.set_title(title)
        ax1.legend(loc='best')
        ax1.grid(True, alpha=0.3)
        
        # Error plot
        for i, (name, values) in enumerate(approximations.items()):
            errors = [v - a for v, a in zip(values, actual)]
            ax2.plot(x_values, errors, colors[i % len(colors)] + '-', 
                    linewidth=1, label=f'{name} error')
        
        ax2.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
        ax2.set_xlabel('x')
        ax2.set_ylabel('Error (approximation - actual)')
        ax2.set_title('Approximation Errors')
        ax2.legend(loc='best')
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        return fig
    
    def plot_relative_errors(self, x_values: List[int],
                            actual: List[int],
                            approximations: Dict[str, List[float]]):
        """
        Plot relative errors (percent) for approximations.
        """
        fig = plt.figure(figsize=self.figsize)
        
        for name, values in approximations.items():
            relative_errors = []
            for v, a in zip(values, actual):
                if a > 0:
                    relative_errors.append(100 * (v - a) / a)
                else:
                    relative_errors.append(0)
            
            plt.semilogx(x_values, relative_errors, '-', linewidth=1.5, label=name)
        
        plt.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
        plt.xlabel('x (log scale)')
        plt.ylabel('Relative Error (%)')
        plt.title('Relative Errors of Prime Counting Approximations')
        plt.legend(loc='best')
        plt.grid(True, alpha=0.3)
        
        return fig
    
    def plot_prime_density(self, x_values: List[int],
                          empirical_density: List[float],
                          theoretical_density: List[float]):
        """
        Plot prime density: empirical vs theoretical 1/ln(x).
        """
        fig = plt.figure(figsize=self.figsize)
        
        plt.plot(x_values, empirical_density, 'b-', linewidth=2, 
                label='Empirical density')
        plt.plot(x_values, theoretical_density, 'r--', linewidth=2,
                label='1/ln(x) (theoretical)')
        
        plt.xlabel('x')
        plt.ylabel('Prime density')
        plt.title('Prime Density: Empirical vs Theoretical')
        plt.legend(loc='best')
        plt.grid(True, alpha=0.3)
        
        return fig
    
    def plot_prime_gaps(self, gaps: List[int], limit: int):
        """
        Visualize the distribution of gaps between consecutive primes.
        """
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        # Gap sequence plot
        ax1.plot(range(len(gaps)), gaps, 'b-', linewidth=0.5)
        ax1.set_xlabel('Prime index')
        ax1.set_ylabel('Gap size')
        ax1.set_title(f'Prime Gaps up to {limit}')
        ax1.grid(True, alpha=0.3)
        
        # Gap histogram
        unique_gaps = sorted(set(gaps))
        gap_counts = [gaps.count(g) for g in unique_gaps]
        
        ax2.bar(unique_gaps[:20], gap_counts[:20])  # Show first 20 gap sizes
        ax2.set_xlabel('Gap size')
        ax2.set_ylabel('Frequency')
        ax2.set_title('Distribution of Gap Sizes')
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        return fig
    
    def create_interactive_comparison(self, x_values: List[int],
                                    actual: List[int],
                                    approximations: Dict[str, List[float]]):
        """
        Create an interactive Plotly plot for exploring approximations.
        """
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=('Prime Counting Function', 'Approximation Errors'),
            vertical_spacing=0.12
        )
        
        # Add actual π(x)
        fig.add_trace(
            go.Scatter(x=x_values, y=actual, mode='lines',
                      name='π(x) actual', line=dict(color='black', width=2)),
            row=1, col=1
        )
        
        colors = ['blue', 'red', 'green', 'purple', 'orange', 'cyan']
        
        # Add approximations
        for i, (name, values) in enumerate(approximations.items()):
            fig.add_trace(
                go.Scatter(x=x_values, y=values, mode='lines',
                          name=name, line=dict(color=colors[i % len(colors)], dash='dash')),
                row=1, col=1
            )
            
            # Add error plot
            errors = [v - a for v, a in zip(values, actual)]
            fig.add_trace(
                go.Scatter(x=x_values, y=errors, mode='lines',
                          name=f'{name} error', line=dict(color=colors[i % len(colors)])),
                row=2, col=1
            )
        
        # Add zero line to error plot
        fig.add_hline(y=0, line_dash="solid", line_color="black", 
                     line_width=0.5, row=2, col=1)
        
        fig.update_xaxes(title_text="x", row=2, col=1)
        fig.update_yaxes(title_text="Count", row=1, col=1)
        fig.update_yaxes(title_text="Error", row=2, col=1)
        
        fig.update_layout(
            title="Interactive Prime Counting Comparison",
            height=800,
            hovermode='x unified'
        )
        
        return fig
    
    def plot_ulam_spiral(self, limit: int, size: int = 10):
        """
        Create Ulam spiral visualization of primes.
        """
        # Generate spiral coordinates
        coordinates = []
        x, y = 0, 0
        dx, dy = 0, -1
        
        for i in range(1, limit + 1):
            coordinates.append((x, y, i))
            
            if x == y or (x < 0 and x == -y) or (x > 0 and x == 1 - y):
                dx, dy = -dy, dx
            x, y = x + dx, y + dy
        
        # Create plot
        fig = plt.figure(figsize=(10, 10))
        ax = plt.gca()
        
        # Use fundamentals to check primality
        from core.fundamentals import PrimeFundamentals
        pf = PrimeFundamentals()
        
        for x, y, n in coordinates:
            if pf.is_prime(n):
                ax.plot(x, y, 'r.', markersize=2)
            else:
                ax.plot(x, y, 'k.', markersize=0.5, alpha=0.3)
        
        ax.set_aspect('equal')
        ax.set_title(f'Ulam Spiral (n = 1 to {limit})')
        ax.grid(True, alpha=0.2)
        
        return fig
    
    def plot_riemann_zeta_landscape(self, real_range: Tuple[float, float],
                                   imag_range: Tuple[float, float],
                                   resolution: int = 100):
        """
        Visualize the Riemann zeta function in the critical strip.
        This is a placeholder - full implementation requires complex analysis.
        """
        # Create grid
        real = np.linspace(real_range[0], real_range[1], resolution)
        imag = np.linspace(imag_range[0], imag_range[1], resolution)
        Real, Imag = np.meshgrid(real, imag)
        
        # Placeholder for zeta function values
        # In practice, this would compute actual zeta values
        Z = np.exp(-Real**2 - Imag**2) * np.cos(2 * np.pi * Imag)
        
        fig = plt.figure(figsize=(12, 10))
        
        # Contour plot
        ax1 = plt.subplot(2, 2, 1)
        contour = ax1.contour(Real, Imag, Z, levels=20)
        ax1.clabel(contour, inline=True, fontsize=8)
        ax1.axvline(x=0.5, color='r', linestyle='--', label='Critical line')
        ax1.set_xlabel('Real part')
        ax1.set_ylabel('Imaginary part')
        ax1.set_title('Riemann Zeta Function (Contour)')
        ax1.legend()
        
        # Heat map
        ax2 = plt.subplot(2, 2, 2)
        im = ax2.imshow(Z, extent=[real_range[0], real_range[1], 
                                  imag_range[0], imag_range[1]],
                       origin='lower', cmap='RdBu', aspect='auto')
        ax2.axvline(x=0.5, color='yellow', linestyle='--')
        ax2.set_xlabel('Real part')
        ax2.set_ylabel('Imaginary part')
        ax2.set_title('Riemann Zeta Function (Heat Map)')
        plt.colorbar(im, ax=ax2)
        
        # 3D surface (if possible)
        ax3 = plt.subplot(2, 2, 3, projection='3d')
        ax3.plot_surface(Real, Imag, Z, cmap='viridis', alpha=0.8)
        ax3.set_xlabel('Real part')
        ax3.set_ylabel('Imaginary part')
        ax3.set_zlabel('|ζ(s)|')
        ax3.set_title('3D Landscape')
        
        # Critical line plot
        ax4 = plt.subplot(2, 2, 4)
        critical_line_values = Z[resolution//2, :]  # Values at Re(s) = 0.5
        ax4.plot(imag, critical_line_values)
        ax4.set_xlabel('Imaginary part')
        ax4.set_ylabel('|ζ(0.5 + it)|')
        ax4.set_title('Values along Critical Line')
        ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        return fig


# Example usage
if __name__ == "__main__":
    import sys
    import os
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    
    from core.fundamentals import PrimeFundamentals
    from core.counting import PrimeCounter
    from core.approximations import PrimeApproximations
    
    # Initialize components
    pf = PrimeFundamentals()
    counter = PrimeCounter()
    approx = PrimeApproximations()
    viz = PrimeVisualizer()
    
    # Generate data
    x_values = [10, 50, 100, 500, 1000, 5000, 10000]
    actual = [counter.prime_pi(x) for x in x_values]
    
    # Calculate approximations
    approximations = {
        'x/ln(x)': [approx.naive_approximation(x) for x in x_values],
        'Li(x)': [approx.logarithmic_integral(x) for x in x_values],
        'Legendre': [approx.legendre_approximation(x) for x in x_values]
    }
    
    # Create visualization
    fig = viz.plot_prime_counting_comparison(x_values, actual, approximations)
    plt.show()
    
    # Create Ulam spiral
    spiral_fig = viz.plot_ulam_spiral(200, size=20)
    plt.show()