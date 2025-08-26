#!/usr/bin/env python3
"""
The Deep Unity: Linear → Circle → Spiral → Zeros
==================================================
Visualizing how infinity meets the circle at the Riemann zeros
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import FancyBboxPatch, Circle
import matplotlib.patches as mpatches
from mpl_toolkits.mplot3d import Axes3D
from core.fundamentals import PrimeFundamentals
from core.riemann import RiemannZeta

pf = PrimeFundamentals()
zeta = RiemannZeta()

def create_deep_unity_visualization():
    """Create a comprehensive visualization of the deep unity."""
    
    fig = plt.figure(figsize=(20, 12))
    gs = fig.add_gridspec(3, 4, hspace=0.3, wspace=0.3)
    
    # Color scheme
    prime_color = '#FF6B6B'
    composite_color = '#4ECDC4'
    zero_color = '#FFD93D'
    line_color = '#95E1D3'
    
    print("\nCreating Deep Unity Visualization...")
    print("="*60)
    
    # ========== PANEL 1: Linear counting ==========
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.set_title("1. Linear: Counting 1,2,3...", fontsize=12, fontweight='bold')
    
    # Number line
    numbers = range(1, 31)
    primes_small = set(pf.sieve_of_eratosthenes(30))
    
    for n in numbers:
        if n in primes_small:
            ax1.scatter(n, 0, s=100, c=prime_color, zorder=3)
            ax1.text(n, -0.15, str(n), ha='center', fontsize=8, color=prime_color)
        else:
            ax1.scatter(n, 0, s=50, c=composite_color, alpha=0.5, zorder=2)
            ax1.text(n, -0.15, str(n), ha='center', fontsize=6, alpha=0.5)
    
    ax1.axhline(y=0, color='black', linewidth=1)
    ax1.arrow(30, 0, 5, 0, head_width=0.05, head_length=1, fc='black', ec='black')
    ax1.text(33, -0.3, '→ ∞', fontsize=12)
    
    ax1.set_xlim(0, 35)
    ax1.set_ylim(-0.5, 0.5)
    ax1.axis('off')
    
    # ========== PANEL 2: Wrap around circle ==========
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_title("2. Wrap on Circle (mod 6)", fontsize=12, fontweight='bold')
    
    # Draw circle with positions
    theta = np.linspace(0, 2*np.pi, 7)  # 6 positions + return to start
    radius = 1
    
    # Draw circle
    circle = Circle((0, 0), radius, fill=False, color='black', linewidth=2)
    ax2.add_patch(circle)
    
    # Mark positions
    for i in range(6):
        x = radius * np.cos(theta[i] - np.pi/2)  # Start at top
        y = radius * np.sin(theta[i] - np.pi/2)
        
        # Count primes at this position mod 6
        primes_at_pos = [p for p in pf.sieve_of_eratosthenes(100) if p % 6 == i]
        
        if len(primes_at_pos) > 2:  # Positions 1 and 5
            ax2.scatter(x, y, s=300, c=prime_color, alpha=0.7)
        else:
            ax2.scatter(x, y, s=100, c=composite_color, alpha=0.3)
        
        ax2.text(x*1.3, y*1.3, f"{i}", ha='center', va='center', fontsize=10)
        ax2.text(x*0.7, y*0.7, f"{len(primes_at_pos)}", ha='center', va='center', 
                fontsize=8, color='white' if len(primes_at_pos) > 2 else 'black')
    
    ax2.set_xlim(-2, 2)
    ax2.set_ylim(-2, 2)
    ax2.set_aspect('equal')
    ax2.axis('off')
    ax2.text(0, -1.8, "Primes cluster at 1,5 (mod 6)", ha='center', fontsize=9)
    
    # ========== PANEL 3: Spiral outward ==========
    ax3 = fig.add_subplot(gs[0, 2])
    ax3.set_title("3. Spiral: Adding Radius", fontsize=12, fontweight='bold')
    
    # Archimedean spiral with primes highlighted
    theta = np.linspace(0, 6*np.pi, 1000)
    r = theta / (2*np.pi)  # One unit per revolution
    x = r * np.cos(theta)
    y = r * np.sin(theta)
    
    ax3.plot(x, y, color=line_color, linewidth=1, alpha=0.5)
    
    # Mark integers on spiral
    for n in range(1, 100):
        theta_n = n * 0.3
        r_n = theta_n / (2*np.pi)
        x_n = r_n * np.cos(theta_n)
        y_n = r_n * np.sin(theta_n)
        
        if n in pf.sieve_of_eratosthenes(100):
            ax3.plot(x_n, y_n, 'o', color=prime_color, markersize=3)
    
    ax3.set_aspect('equal')
    ax3.axis('off')
    ax3.text(0, -3.5, "Numbers spiral outward", ha='center', fontsize=9)
    
    # ========== PANEL 4: Logarithmic transformation ==========
    ax4 = fig.add_subplot(gs[0, 3])
    ax4.set_title("4. Log Spiral: e^(a+iθ)", fontsize=12, fontweight='bold')
    
    # Logarithmic spiral
    theta = np.linspace(0, 4*np.pi, 500)
    a = 0.15  # Growth rate
    r = np.exp(a * theta)
    x = r * np.cos(theta)
    y = r * np.sin(theta)
    
    ax4.plot(x, y, color='purple', linewidth=2, alpha=0.7)
    
    # Show self-similarity
    for k in range(4):
        theta_k = k * 2 * np.pi
        r_k = np.exp(a * theta_k)
        x_k = r_k * np.cos(theta_k)
        y_k = r_k * np.sin(theta_k)
        ax4.plot(x_k, y_k, 'o', color=zero_color, markersize=10)
        ax4.text(x_k*1.1, y_k*1.1, f"e^{k}×", fontsize=8)
    
    ax4.set_aspect('equal')
    ax4.axis('off')
    ax4.text(0, -15, "Self-similar at all scales", ha='center', fontsize=9)
    
    # ========== PANEL 5: Prime contributions as rotating vectors ==========
    ax5 = fig.add_subplot(gs[1, :2])
    ax5.set_title("5. Each Prime Contributes a Rotating Vector", fontsize=12, fontweight='bold')
    
    t = 14.134  # First Riemann zero
    primes = pf.sieve_of_eratosthenes(50)
    
    # Show individual prime contributions
    cumsum = 0
    origin_x = []
    origin_y = []
    vec_x = []
    vec_y = []
    
    for i, p in enumerate(primes[:15]):
        contribution = p**(-0.5) * np.exp(-1j * t * np.log(p))
        
        origin_x.append(cumsum.real if cumsum else 0)
        origin_y.append(cumsum.imag if cumsum else 0)
        vec_x.append(contribution.real)
        vec_y.append(contribution.imag)
        
        cumsum += contribution
    
    # Draw vectors
    for i in range(len(origin_x)):
        ax5.arrow(origin_x[i], origin_y[i], vec_x[i], vec_y[i],
                 head_width=0.008, head_length=0.005, 
                 fc=plt.cm.rainbow(i/15), ec=plt.cm.rainbow(i/15), 
                 alpha=0.7, linewidth=1.5)
    
    # Mark the endpoint
    ax5.plot(cumsum.real, cumsum.imag, 'o', color=zero_color, markersize=12, 
            markeredgecolor='black', markeredgewidth=2)
    ax5.plot([0, cumsum.real], [0, cumsum.imag], 'k--', alpha=0.3, linewidth=1)
    
    # Add labels
    ax5.text(0, -0.01, "Start", ha='center', fontsize=8)
    ax5.text(cumsum.real, cumsum.imag-0.02, f"Sum→0", ha='center', fontsize=8, 
            color=zero_color, fontweight='bold')
    
    ax5.axhline(y=0, color='gray', linewidth=0.5, alpha=0.5)
    ax5.axvline(x=0, color='gray', linewidth=0.5, alpha=0.5)
    ax5.set_xlabel("Real part")
    ax5.set_ylabel("Imaginary part")
    ax5.grid(True, alpha=0.3)
    ax5.set_aspect('equal')
    
    # ========== PANEL 6: The spiral to zero ==========
    ax6 = fig.add_subplot(gs[1, 2:])
    ax6.set_title("6. The Spiral Path to a Zero", fontsize=12, fontweight='bold')
    
    # Show cumulative sum spiraling
    partial_sums = []
    cumsum = 0
    
    for p in pf.sieve_of_eratosthenes(200):
        contribution = p**(-0.5) * np.exp(-1j * t * np.log(p))
        cumsum += contribution
        partial_sums.append(cumsum)
    
    real_parts = [s.real for s in partial_sums]
    imag_parts = [s.imag for s in partial_sums]
    
    # Color gradient for the path
    colors = plt.cm.viridis(np.linspace(0, 1, len(real_parts)))
    
    for i in range(len(real_parts)-1):
        ax6.plot(real_parts[i:i+2], imag_parts[i:i+2], 
                color=colors[i], linewidth=1.5, alpha=0.7)
    
    # Mark start and end
    ax6.plot(real_parts[0], imag_parts[0], 'o', color='green', 
            markersize=10, label='Start')
    ax6.plot(real_parts[-1], imag_parts[-1], 'o', color=zero_color, 
            markersize=12, markeredgecolor='black', markeredgewidth=2, 
            label=f'Approaching zero')
    ax6.plot(0, 0, 'x', color='red', markersize=10, markeredgewidth=2, 
            label='Target (0,0)')
    
    ax6.axhline(y=0, color='gray', linewidth=0.5, alpha=0.5)
    ax6.axvline(x=0, color='gray', linewidth=0.5, alpha=0.5)
    ax6.set_xlabel("Real part")
    ax6.set_ylabel("Imaginary part")
    ax6.legend(loc='upper right')
    ax6.grid(True, alpha=0.3)
    
    # ========== PANEL 7: Critical strip with zeros ==========
    ax7 = fig.add_subplot(gs[2, 0:2])
    ax7.set_title("7. The Critical Strip: Where Zeros Live", fontsize=12, fontweight='bold')
    
    # Draw critical strip
    ax7.fill_between([0, 1], [0, 0], [50, 50], alpha=0.2, color='blue')
    ax7.axvline(x=0.5, color='red', linewidth=2, label='Critical line Re(s)=1/2')
    
    # Plot zeros
    for i, t in enumerate(zeta.known_zeros[:15]):
        ax7.plot(0.5, t, 'o', color=zero_color, markersize=8, 
                markeredgecolor='black', markeredgewidth=1)
        if i < 5:
            ax7.text(0.55, t, f'{t:.2f}', fontsize=7)
    
    ax7.set_xlim(-0.1, 1.1)
    ax7.set_ylim(0, 50)
    ax7.set_xlabel("Re(s)")
    ax7.set_ylabel("Im(s) - Height")
    ax7.legend()
    ax7.grid(True, alpha=0.3)
    
    # ========== PANEL 8: 3D spiral of zeros ==========
    ax8 = fig.add_subplot(gs[2, 2:], projection='3d')
    ax8.set_title("8. Zeros Spiral Up the Critical Line", fontsize=12, fontweight='bold')
    
    # Create spiral of zeros
    zeros_t = zeta.known_zeros[:30]
    
    # Spiral parameters
    for i, t in enumerate(zeros_t):
        # Map to cylinder/spiral
        theta = t * 0.5  # Rotation rate
        r = 1  # Constant radius (on critical line)
        x = r * np.cos(theta)
        y = r * np.sin(theta)
        z = t
        
        ax8.scatter(x, y, z, c=zero_color, s=50, 
                   edgecolors='black', linewidths=1)
    
    # Draw connecting spiral
    t_continuous = np.linspace(0, max(zeros_t), 500)
    theta_continuous = t_continuous * 0.5
    x_spiral = np.cos(theta_continuous)
    y_spiral = np.sin(theta_continuous)
    z_spiral = t_continuous
    
    ax8.plot(x_spiral, y_spiral, z_spiral, color='red', 
            linewidth=1, alpha=0.3)
    
    ax8.set_xlabel("Re")
    ax8.set_ylabel("Im (rotated)")
    ax8.set_zlabel("Height t")
    ax8.view_init(elev=20, azim=45)
    
    # ========== Main title and annotations ==========
    fig.suptitle("The Deep Unity: How Infinity Meets the Circle at the Riemann Zeros", 
                fontsize=16, fontweight='bold', y=0.98)
    
    # Add flow arrows between panels
    arrow_props = dict(arrowstyle='->', lw=2, color='gray', alpha=0.5)
    
    # Arrow from panel 1 to 2
    fig.add_artist(mpatches.FancyArrowPatch((0.21, 0.77), (0.29, 0.77),
                  transform=fig.transFigure, **arrow_props))
    
    # Arrow from panel 2 to 3
    fig.add_artist(mpatches.FancyArrowPatch((0.46, 0.77), (0.54, 0.77),
                  transform=fig.transFigure, **arrow_props))
    
    # Arrow from panel 3 to 4
    fig.add_artist(mpatches.FancyArrowPatch((0.71, 0.77), (0.79, 0.77),
                  transform=fig.transFigure, **arrow_props))
    
    # Arrow from panel 4 to 5
    fig.add_artist(mpatches.FancyArrowPatch((0.85, 0.70), (0.30, 0.50),
                  transform=fig.transFigure, **arrow_props))
    
    # Arrow from panel 5 to 6
    fig.add_artist(mpatches.FancyArrowPatch((0.46, 0.45), (0.54, 0.45),
                  transform=fig.transFigure, **arrow_props))
    
    # Arrow from panel 6 to 7
    fig.add_artist(mpatches.FancyArrowPatch((0.70, 0.35), (0.30, 0.15),
                  transform=fig.transFigure, **arrow_props))
    
    # Arrow from panel 7 to 8
    fig.add_artist(mpatches.FancyArrowPatch((0.46, 0.15), (0.54, 0.15),
                  transform=fig.transFigure, **arrow_props))
    
    # Add summary text
    summary_text = """The Journey:
    1→2: Linear becomes circular (modular arithmetic)
    2→3: Circle becomes spiral (adding radius)
    3→4: Spiral becomes logarithmic (multiplicative scaling)
    4→5: Primes contribute rotating vectors
    5→6: Vectors spiral toward zeros
    6→7: Zeros live on the critical line
    7→8: Zeros spiral up in 3D space"""
    
    fig.text(0.02, 0.02, summary_text, fontsize=9, 
            style='italic', bbox=dict(boxstyle="round,pad=0.5", 
            facecolor="lightyellow", alpha=0.8))
    
    plt.tight_layout()
    plt.savefig('results/deep_unity_visualization.png', dpi=150, bbox_inches='tight')
    print("\n✓ Saved comprehensive visualization to results/deep_unity_visualization.png")
    
    return fig

def create_animated_spiral():
    """Create an animated version showing the flow."""
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 7))
    
    # Left: number line wrapping into spiral
    ax1.set_title("Numbers Wrapping into Spiral")
    ax1.set_xlim(-3, 3)
    ax1.set_ylim(-3, 3)
    ax1.set_aspect('equal')
    ax1.grid(True, alpha=0.3)
    
    # Right: Prime contributions spiraling to zero
    ax2.set_title("Prime Contributions → Zero")
    ax2.set_xlim(-0.2, 0.2)
    ax2.set_ylim(-0.2, 0.2)
    ax2.set_aspect('equal')
    ax2.grid(True, alpha=0.3)
    
    # Initialize plots
    spiral_line, = ax1.plot([], [], 'b-', alpha=0.5)
    prime_dots, = ax1.plot([], [], 'ro', markersize=4)
    
    contribution_line, = ax2.plot([], [], 'g-', alpha=0.7)
    current_point, = ax2.plot([], [], 'yo', markersize=8)
    
    primes = set(pf.sieve_of_eratosthenes(200))
    t = 14.134  # First zero
    
    def init():
        return spiral_line, prime_dots, contribution_line, current_point
    
    def animate(frame):
        # Left plot: spiral
        n = frame * 2
        theta = np.linspace(0, n * 0.1, n)
        r = theta / (2 * np.pi)
        x = r * np.cos(theta)
        y = r * np.sin(theta)
        spiral_line.set_data(x, y)
        
        # Mark primes
        prime_x = []
        prime_y = []
        for i in range(1, n):
            if i in primes:
                theta_i = i * 0.1
                r_i = theta_i / (2 * np.pi)
                prime_x.append(r_i * np.cos(theta_i))
                prime_y.append(r_i * np.sin(theta_i))
        prime_dots.set_data(prime_x, prime_y)
        
        # Right plot: contributions
        cumsum = 0
        path_x = [0]
        path_y = [0]
        
        for p in list(pf.sieve_of_eratosthenes(min(frame, 100))):
            contribution = p**(-0.5) * np.exp(-1j * t * np.log(p))
            cumsum += contribution
            path_x.append(cumsum.real)
            path_y.append(cumsum.imag)
        
        contribution_line.set_data(path_x, path_y)
        if len(path_x) > 0:
            current_point.set_data([path_x[-1]], [path_y[-1]])
        
        return spiral_line, prime_dots, contribution_line, current_point
    
    anim = FuncAnimation(fig, animate, init_func=init, 
                        frames=100, interval=50, blit=True)
    
    plt.suptitle("The Dynamic Unity: Linear → Spiral → Zero", fontsize=14)
    
    # Save as static image of final frame
    animate(99)
    plt.savefig('results/spiral_animation_final.png', dpi=100)
    print("✓ Saved animation final frame to results/spiral_animation_final.png")
    
    return fig

if __name__ == "__main__":
    import os
    os.makedirs('results', exist_ok=True)
    
    print("\n" + "="*60)
    print("VISUALIZING THE DEEP UNITY")
    print("Where Linear, Circular, and Infinite Meet")
    print("="*60)
    
    # Create main visualization
    fig = create_deep_unity_visualization()
    
    # Create animated version
    anim_fig = create_animated_spiral()
    
    print("\n" + "="*60)
    print("THE COMPLETE PICTURE")
    print("="*60)
    
    print("""
    The visualization shows the complete journey:
    
    1. LINEAR: We start counting 1, 2, 3...
       → Primes appear "randomly" in the sequence
    
    2. CIRCULAR: Wrap numbers on a circle (mod n)
       → Primes cluster at certain positions
    
    3. SPIRAL: Add radius as we wrap
       → Numbers spiral outward to infinity
    
    4. LOGARITHMIC: Apply log transformation
       → Get self-similar spiral (multiplicative → additive)
    
    5. PRIME VECTORS: Each prime contributes e^(-it·ln(p))/√p
       → Rotating vectors in complex plane
    
    6. CONVERGENCE: Vectors spiral toward zeros
       → At special t values, sum → 0
    
    7. CRITICAL STRIP: Zeros live at Re(s) = 1/2
       → The mysterious critical line
    
    8. 3D SPIRAL: Zeros spiral up the critical line
       → The infinite helix of zeros
    
    This is the DEEP UNITY:
    • Counting (linear) becomes rotation (circular)
    • Finite circles become infinite spirals
    • Primes create waves that cancel at zeros
    • The zeros encode ALL prime information
    • Everything meets at the logarithmic spiral!
    
    The Riemann Hypothesis says: ALL zeros stay on the line
    as this spiral extends to infinity.
    """)
    
    # plt.show()  # Comment out for non-interactive mode
    print("\n✓ All visualizations saved successfully!")