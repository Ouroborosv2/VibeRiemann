"""
Visualization Suite for Building Up to the Riemann Hypothesis
These plots show the journey from simple patterns to deep insights.
"""

import sys
import os
# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import matplotlib.pyplot as plt
import numpy as np
from matplotlib import cm
from mpl_toolkits.mplot3d import Axes3D
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from typing import List, Dict, Tuple
import seaborn as sns

# Set style
try:
    plt.style.use('seaborn-v0_8-darkgrid')
except:
    plt.style.use('seaborn-darkgrid')
sns.set_palette("husl")

class RiemannHypothesisVisualizer:
    """
    Comprehensive visualizations building up to the Riemann Hypothesis.
    Each plot reveals a layer of understanding.
    """
    
    def __init__(self):
        self.figsize = (14, 10)
    
    def plot_1_prime_staircase(self, limit: int = 1000):
        """
        FOUNDATION: The prime counting function π(x) as a staircase.
        Shows the irregular but predictable growth.
        """
        from core.counting import PrimeCounter
        from core.approximations import PrimeApproximations
        
        counter = PrimeCounter()
        approx = PrimeApproximations()
        
        # Generate data
        x_values = range(2, limit + 1)
        pi_values = [counter.prime_pi(x) for x in x_values]
        
        # Approximations
        li_values = [approx.logarithmic_integral(x) for x in x_values]
        simple_values = [x/np.log(x) if x > 1 else 0 for x in x_values]
        
        # Create plot
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))
        
        # Main plot: Staircase function
        ax1.plot(x_values, pi_values, 'k-', linewidth=1, label='π(x) actual')
        ax1.plot(x_values, li_values, 'r--', alpha=0.7, label='Li(x)')
        ax1.plot(x_values, simple_values, 'b--', alpha=0.7, label='x/ln(x)')
        
        ax1.set_xlabel('x', fontsize=12)
        ax1.set_ylabel('Number of primes ≤ x', fontsize=12)
        ax1.set_title('The Prime Counting Function: Irregular Steps, Predictable Growth', 
                     fontsize=14, fontweight='bold')
        ax1.legend(loc='upper left')
        ax1.grid(True, alpha=0.3)
        
        # Zoom inset
        from mpl_toolkits.axes_grid1.inset_locator import inset_axes
        axins = inset_axes(ax1, width="40%", height="40%", loc='lower right')
        zoom_start, zoom_end = 100, 200
        zoom_x = range(zoom_start, zoom_end)
        zoom_pi = [counter.prime_pi(x) for x in zoom_x]
        zoom_li = [approx.logarithmic_integral(x) for x in zoom_x]
        
        axins.plot(zoom_x, zoom_pi, 'k-', linewidth=2)
        axins.plot(zoom_x, zoom_li, 'r--', linewidth=1)
        axins.set_xlim(zoom_start, zoom_end)
        axins.grid(True, alpha=0.3)
        
        # Error plot
        errors = [li - pi for li, pi in zip(li_values, pi_values)]
        ax2.plot(x_values, errors, 'g-', linewidth=1)
        ax2.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
        ax2.fill_between(x_values, 0, errors, alpha=0.3, color='green')
        
        ax2.set_xlabel('x', fontsize=12)
        ax2.set_ylabel('Li(x) - π(x)', fontsize=12)
        ax2.set_title('The Error Oscillates! This is the key to Riemann\'s insight', 
                     fontsize=12)
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        return fig
    
    def plot_2_density_evolution(self, max_x: int = 10000):
        """
        PATTERN: How prime density 1/ln(x) emerges.
        Shows local vs global density.
        """
        from core.counting import PrimeCounter, PrimeDensityAnalyzer
        
        counter = PrimeCounter()
        analyzer = PrimeDensityAnalyzer()
        
        # Sample points logarithmically
        x_values = np.logspace(1, np.log10(max_x), 100)
        
        # Calculate densities
        theoretical = [1/np.log(x) if x > 1 else 0 for x in x_values]
        empirical_small = [counter.prime_density(int(x), window=int(x/10)) 
                          for x in x_values]
        empirical_large = [counter.prime_density(int(x), window=int(x/2)) 
                          for x in x_values]
        
        # Create plot
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        # Density comparison
        ax1.semilogx(x_values, theoretical, 'r-', linewidth=2, 
                    label='1/ln(x) (theoretical)')
        ax1.semilogx(x_values, empirical_small, 'b:', linewidth=1, 
                    label='Local density (10% window)')
        ax1.semilogx(x_values, empirical_large, 'g--', linewidth=1.5, 
                    label='Regional density (50% window)')
        
        ax1.set_xlabel('x (log scale)', fontsize=12)
        ax1.set_ylabel('Prime density', fontsize=12)
        ax1.set_title('Prime Density: From Chaos to Order', fontsize=14, fontweight='bold')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Relative difference
        rel_diff_small = [(e - t)/t * 100 if t > 0 else 0 
                         for e, t in zip(empirical_small, theoretical)]
        rel_diff_large = [(e - t)/t * 100 if t > 0 else 0 
                         for e, t in zip(empirical_large, theoretical)]
        
        ax2.semilogx(x_values, rel_diff_small, 'b:', linewidth=1, 
                    label='Local variation')
        ax2.semilogx(x_values, rel_diff_large, 'g--', linewidth=1.5, 
                    label='Regional variation')
        ax2.axhline(y=0, color='r', linestyle='-', linewidth=1)
        
        ax2.set_xlabel('x (log scale)', fontsize=12)
        ax2.set_ylabel('% difference from 1/ln(x)', fontsize=12)
        ax2.set_title('Convergence to Theoretical Density', fontsize=12)
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        return fig
    
    def plot_3_error_oscillations(self, max_x: int = 100000):
        """
        INSIGHT: The error term oscillates in a complex pattern.
        This is what Riemann explained with his zeros.
        """
        from core.riemann import RiemannVisualizationData
        
        viz_data = RiemannVisualizationData()
        data = viz_data.error_oscillation_data(max_x, 200)
        
        # Create multi-panel plot
        fig = plt.figure(figsize=(14, 10))
        
        # Main error plot
        ax1 = plt.subplot(3, 1, 1)
        ax1.semilogx(data['x'], data['error'], 'b-', linewidth=1.5)
        ax1.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
        ax1.fill_between(data['x'], 0, data['error'], alpha=0.3)
        ax1.set_ylabel('Li(x) - π(x)', fontsize=12)
        ax1.set_title('The Mysterious Oscillation: Li(x) - π(x)', 
                     fontsize=14, fontweight='bold')
        ax1.grid(True, alpha=0.3)
        
        # Normalized error
        ax2 = plt.subplot(3, 1, 2)
        ax2.semilogx(data['x'], data['log_error'], 'g-', linewidth=1.5)
        ax2.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
        ax2.set_ylabel('(Li(x) - π(x)) / √x', fontsize=12)
        ax2.set_title('Normalized Error: Reveals Bounded Oscillation', fontsize=12)
        ax2.grid(True, alpha=0.3)
        
        # Relative error
        ax3 = plt.subplot(3, 1, 3)
        ax3.semilogx(data['x'], np.array(data['relative_error']) * 100, 
                    'r-', linewidth=1.5)
        ax3.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
        ax3.set_xlabel('x (log scale)', fontsize=12)
        ax3.set_ylabel('Relative error (%)', fontsize=12)
        ax3.set_title('Relative Error Decreases But Never Stops Oscillating', fontsize=12)
        ax3.grid(True, alpha=0.3)
        
        plt.tight_layout()
        return fig
    
    def plot_4_zeta_landscape(self, imag_max: float = 50):
        """
        THE ZETA FUNCTION: Riemann's Revolutionary Tool.
        Shows the critical strip and the mysterious zeros.
        """
        from core.riemann import RiemannVisualizationData
        
        viz_data = RiemannVisualizationData()
        data = viz_data.critical_strip_data(
            real_range=(0, 1),
            imag_range=(0, imag_max),
            resolution=100
        )
        
        # Create figure with subplots
        fig = plt.figure(figsize=(14, 10))
        
        # 3D surface plot
        ax1 = fig.add_subplot(2, 2, 1, projection='3d')
        
        # Create mesh
        real_mesh = np.linspace(0, 1, 50)
        imag_mesh = np.linspace(0, imag_max, 50)
        Real, Imag = np.meshgrid(real_mesh, imag_mesh)
        
        # Calculate |zeta| values (simplified for visualization)
        Z = np.exp(-Real) * np.sqrt(1 + np.cos(2 * np.pi * Imag / 10))
        
        surf = ax1.plot_surface(Real, Imag, Z, cmap='viridis', alpha=0.8)
        ax1.set_xlabel('Real part')
        ax1.set_ylabel('Imaginary part')
        ax1.set_zlabel('|ζ(s)|')
        ax1.set_title('The Zeta Landscape', fontsize=12, fontweight='bold')
        
        # Critical line plot
        ax2 = fig.add_subplot(2, 2, 2)
        critical_values = [d['abs'] for d in data['critical_line']]
        critical_t = [d['t'] for d in data['critical_line']]
        
        ax2.plot(critical_t, critical_values, 'r-', linewidth=2)
        ax2.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
        
        # Mark known zeros
        from core.riemann import RiemannZeta
        zeta = RiemannZeta()
        for t in zeta.known_zeros[:5]:
            if t <= imag_max:
                ax2.plot(t, 0, 'go', markersize=8)
                ax2.annotate(f'{t:.2f}', (t, 0.1), fontsize=8)
        
        ax2.set_xlabel('Imaginary part t', fontsize=12)
        ax2.set_ylabel('|ζ(1/2 + it)|', fontsize=12)
        ax2.set_title('The Critical Line: Where All Zeros Should Lie', 
                     fontsize=12, fontweight='bold')
        ax2.grid(True, alpha=0.3)
        
        # Heat map of critical strip
        ax3 = fig.add_subplot(2, 2, 3)
        extent = [0, 1, 0, imag_max]
        im = ax3.imshow(np.array(data['grid_values']).T, 
                       extent=extent, aspect='auto', 
                       cmap='RdBu', origin='lower')
        ax3.axvline(x=0.5, color='yellow', linestyle='--', linewidth=2, 
                   label='Critical line')
        ax3.set_xlabel('Real part', fontsize=12)
        ax3.set_ylabel('Imaginary part', fontsize=12)
        ax3.set_title('Heat Map: The Critical Strip', fontsize=12)
        ax3.legend()
        plt.colorbar(im, ax=ax3)
        
        # Symmetry demonstration
        ax4 = fig.add_subplot(2, 2, 4)
        ax4.text(0.5, 0.9, 'The Functional Equation', 
                ha='center', fontsize=14, fontweight='bold',
                transform=ax4.transAxes)
        ax4.text(0.5, 0.7, 'ζ(s) = 2^s π^(s-1) sin(πs/2) Γ(1-s) ζ(1-s)', 
                ha='center', fontsize=12, family='monospace',
                transform=ax4.transAxes)
        ax4.text(0.5, 0.5, 'This equation creates symmetry about Re(s) = 1/2', 
                ha='center', fontsize=11,
                transform=ax4.transAxes)
        ax4.text(0.5, 0.3, 'The Riemann Hypothesis:', 
                ha='center', fontsize=12, fontweight='bold',
                transform=ax4.transAxes)
        ax4.text(0.5, 0.1, 'All non-trivial zeros lie on Re(s) = 1/2', 
                ha='center', fontsize=11, style='italic',
                transform=ax4.transAxes)
        ax4.axis('off')
        
        plt.tight_layout()
        return fig
    
    def plot_5_zero_contributions(self, x: float = 10000):
        """
        HOW ZEROS CREATE THE OSCILLATION: Each zero contributes a wave.
        This shows how they combine to create the complex pattern.
        """
        from core.riemann import RiemannZeta
        
        zeta = RiemannZeta()
        
        # Create figure
        fig, axes = plt.subplots(3, 2, figsize=(14, 10))
        
        # Parameters
        t_values = zeta.known_zeros[:5]
        x_range = np.linspace(100, x, 1000)
        
        # Individual contributions
        for i, t in enumerate(t_values):
            ax = axes[i // 2, i % 2]
            
            # Wave from this zero
            contribution = 2 * np.sqrt(x_range) * np.cos(t * np.log(x_range)) / np.log(x_range)
            
            ax.plot(x_range, contribution, linewidth=1.5)
            ax.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
            ax.set_title(f'Zero at 1/2 + {t:.3f}i', fontsize=10)
            ax.grid(True, alpha=0.3)
            
            if i >= 3:
                ax.set_xlabel('x')
            ax.set_ylabel('Contribution')
        
        # Combined effect
        ax = axes[2, 1]
        total = np.zeros_like(x_range)
        colors = plt.cm.rainbow(np.linspace(0, 1, len(t_values)))
        
        for i, t in enumerate(t_values):
            contribution = 2 * np.sqrt(x_range) * np.cos(t * np.log(x_range)) / np.log(x_range)
            total += contribution
            ax.plot(x_range, total, color=colors[i], alpha=0.7, 
                   label=f'Sum of first {i+1}')
        
        ax.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
        ax.set_xlabel('x')
        ax.set_ylabel('Cumulative contribution')
        ax.set_title('How Zeros Combine to Create the Oscillation', fontsize=10)
        ax.legend(fontsize=8)
        ax.grid(True, alpha=0.3)
        
        plt.suptitle('Each Zero of ζ(s) Contributes a Wave to the Error Term', 
                    fontsize=14, fontweight='bold')
        plt.tight_layout()
        return fig
    
    def create_interactive_critical_strip(self):
        """
        Interactive 3D visualization of the critical strip using Plotly.
        """
        from core.riemann import RiemannVisualizationData
        
        viz_data = RiemannVisualizationData()
        
        # Generate grid
        real_range = np.linspace(0, 1, 50)
        imag_range = np.linspace(0, 40, 50)
        Real, Imag = np.meshgrid(real_range, imag_range)
        
        # Simplified zeta values for visualization
        Z = np.exp(-Real) * np.sqrt(1 + np.cos(2 * np.pi * Imag / 10))
        
        # Create 3D surface
        fig = go.Figure(data=[go.Surface(
            x=Real,
            y=Imag,
            z=Z,
            colorscale='Viridis',
            name='|ζ(s)|'
        )])
        
        # Add critical line
        critical_line_x = [0.5] * len(imag_range)
        critical_line_z = np.exp(-0.5) * np.sqrt(1 + np.cos(2 * np.pi * imag_range / 10))
        
        fig.add_trace(go.Scatter3d(
            x=critical_line_x,
            y=imag_range,
            z=critical_line_z,
            mode='lines',
            line=dict(color='red', width=4),
            name='Critical Line Re(s)=1/2'
        ))
        
        # Mark zeros
        from core.riemann import RiemannZeta
        zeta_obj = RiemannZeta()
        zero_positions = []
        for t in zeta_obj.known_zeros[:5]:
            if t <= 40:
                zero_positions.append((0.5, t, 0))
        
        if zero_positions:
            fig.add_trace(go.Scatter3d(
                x=[p[0] for p in zero_positions],
                y=[p[1] for p in zero_positions],
                z=[p[2] for p in zero_positions],
                mode='markers',
                marker=dict(size=8, color='yellow'),
                name='Zeros'
            ))
        
        fig.update_layout(
            title='The Riemann Zeta Function in the Critical Strip',
            scene=dict(
                xaxis_title='Real part',
                yaxis_title='Imaginary part',
                zaxis_title='|ζ(s)|',
                camera=dict(
                    eye=dict(x=1.5, y=1.5, z=1.5)
                )
            ),
            height=700
        )
        
        return fig


def create_comprehensive_visualization_suite():
    """
    Create all visualizations in sequence to tell the complete story.
    """
    viz = RiemannHypothesisVisualizer()
    
    print("Creating Riemann Hypothesis Visualization Suite...")
    print("=" * 60)
    
    # 1. Foundation
    print("\n1. The Prime Staircase - Foundation")
    fig1 = viz.plot_1_prime_staircase(1000)
    plt.savefig('riemann_1_staircase.png', dpi=150, bbox_inches='tight')
    print("   Saved: riemann_1_staircase.png")
    
    # 2. Pattern
    print("\n2. Prime Density Evolution - Emerging Pattern")
    fig2 = viz.plot_2_density_evolution(10000)
    plt.savefig('riemann_2_density.png', dpi=150, bbox_inches='tight')
    print("   Saved: riemann_2_density.png")
    
    # 3. Mystery
    print("\n3. Error Oscillations - The Mystery")
    fig3 = viz.plot_3_error_oscillations(100000)
    plt.savefig('riemann_3_oscillations.png', dpi=150, bbox_inches='tight')
    print("   Saved: riemann_3_oscillations.png")
    
    # 4. Revelation
    print("\n4. The Zeta Landscape - Riemann's Tool")
    fig4 = viz.plot_4_zeta_landscape(50)
    plt.savefig('riemann_4_zeta.png', dpi=150, bbox_inches='tight')
    print("   Saved: riemann_4_zeta.png")
    
    # 5. Understanding
    print("\n5. Zero Contributions - How It Works")
    fig5 = viz.plot_5_zero_contributions(10000)
    plt.savefig('riemann_5_zeros.png', dpi=150, bbox_inches='tight')
    print("   Saved: riemann_5_zeros.png")
    
    # 6. Interactive
    print("\n6. Creating Interactive 3D Visualization...")
    fig_interactive = viz.create_interactive_critical_strip()
    fig_interactive.write_html('riemann_interactive.html')
    print("   Saved: riemann_interactive.html")
    
    print("\n" + "=" * 60)
    print("Visualization suite complete!")
    print("\nThe visualizations show:")
    print("1. How primes create an irregular but predictable pattern")
    print("2. How density emerges from chaos")
    print("3. The mysterious oscillation that needed explaining")
    print("4. Riemann's zeta function and the critical strip")
    print("5. How zeros create the oscillation pattern")
    print("6. Interactive exploration of the critical strip")
    
    return [fig1, fig2, fig3, fig4, fig5, fig_interactive]


if __name__ == "__main__":
    # Create the complete visualization suite
    figures = create_comprehensive_visualization_suite()
    
    # Show plots
    plt.show()