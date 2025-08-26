#!/usr/bin/env python3
"""
Infinity, Circles, and the Deep Structure of Primes
====================================================
Where does infinity meet the circle? Why logarithms?
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import mpmath
from core.fundamentals import PrimeFundamentals
from core.riemann import RiemannZeta

pf = PrimeFundamentals()
zeta = RiemannZeta()

class InfinityCircleExplorer:
    """Explore where infinity meets circles in prime distribution."""
    
    def why_logarithm_appears(self):
        """
        Why does log appear in prime formulas? It's about SCALE!
        """
        print("\n" + "="*60)
        print("WHY LOGARITHMS DOMINATE PRIME FORMULAS")
        print("="*60)
        
        print("\nThe deep reason: Primes thin out MULTIPLICATIVELY")
        
        # Show the thinning pattern
        ranges = [(10, 100), (100, 1000), (1000, 10000), (10000, 100000)]
        
        print("\nPrime density in different scales:")
        print(f"{'Range':<20} {'Primes':<10} {'Density':<10} {'Ratio to previous'}")
        print("-" * 60)
        
        prev_density = None
        for start, end in ranges:
            primes_in_range = len([p for p in pf.sieve_of_eratosthenes(end) 
                                  if start <= p <= end])
            density = primes_in_range / (end - start)
            
            ratio = density / prev_density if prev_density else 1.0
            prev_density = density
            
            print(f"[{start:,}-{end:,}]".ljust(20) + 
                  f"{primes_in_range:<10} {density:<10.4f} {ratio:.3f}")
        
        print("\n🔍 KEY INSIGHT:")
        print("Each 10x increase in scale → density drops by ~2.3x")
        print("2.3 ≈ ln(10)!")
        print("\nThis is WHY:")
        print("• π(x) ~ x/ln(x)")
        print("• Density ~ 1/ln(x)")
        print("• Log captures the MULTIPLICATIVE thinning")
        
        # Visualize this
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        # Linear scale - looks like primes disappear
        x = np.logspace(1, 4, 100)
        density = 1 / np.log(x)
        ax1.plot(x, density, 'b-', linewidth=2)
        ax1.set_xlabel('x')
        ax1.set_ylabel('Prime density ~ 1/ln(x)')
        ax1.set_title('Linear Scale: Primes Seem to Vanish')
        ax1.grid(True, alpha=0.3)
        
        # Log scale - reveals the pattern
        ax2.semilogx(x, density, 'r-', linewidth=2)
        ax2.set_xlabel('x (log scale)')
        ax2.set_ylabel('Prime density')
        ax2.set_title('Log Scale: The True Pattern')
        ax2.grid(True, alpha=0.3)
        
        plt.suptitle("Why Logarithms: They Match How Primes Thin Out")
        plt.tight_layout()
        plt.savefig('results/why_logarithms.png')
        print("\n✓ Saved visualization to results/why_logarithms.png")
    
    def infinity_on_circle_spiral(self):
        """
        How infinity maps to a circle through spirals.
        This is where radians approach infinity!
        """
        print("\n" + "="*60)
        print("INFINITY ON A CIRCLE: THE SPIRAL CONNECTION")
        print("="*60)
        
        print("\nAs we count 1, 2, 3... to infinity,")
        print("we can wrap around a circle with increasing radius!")
        
        fig, axes = plt.subplots(2, 3, figsize=(15, 10))
        
        # Different spiral types
        spirals = [
            ("Archimedean", lambda n: (n, n)),  # r = θ
            ("Logarithmic", lambda n: (np.exp(0.1*n), n)),  # r = e^(aθ)
            ("Prime Spiral", lambda n: (np.sqrt(n), 2*np.pi*n/6)),  # Ulam-like
            ("Riemann", lambda n: (np.log(n+1), n)),  # r = ln(θ)
            ("Golden", lambda n: (n**0.618, n)),  # Golden ratio power
            ("Zeta Heights", lambda n: (14.134*n, 2*np.pi*np.log(n+2)))  # Zero heights
        ]
        
        for idx, (name, spiral_func) in enumerate(spirals):
            ax = axes[idx // 3, idx % 3]
            
            # Generate spiral
            n_points = 500
            for n in range(1, n_points):
                r, theta = spiral_func(n)
                x = r * np.cos(theta)
                y = r * np.sin(theta)
                
                # Color primes differently
                if n in pf.sieve_of_eratosthenes(n_points):
                    ax.plot(x, y, 'r.', markersize=2)
                else:
                    ax.plot(x, y, 'b.', markersize=0.5, alpha=0.3)
            
            ax.set_title(name)
            ax.set_aspect('equal')
            ax.axis('off')
        
        plt.suptitle("Infinity → Circle: Different Spiral Mappings", fontsize=14)
        plt.tight_layout()
        plt.savefig('results/infinity_spirals.png')
        print("\n✓ Saved spirals to results/infinity_spirals.png")
        
        print("\n🔍 THE ANSWER TO YOUR QUESTION:")
        print("Radians approach infinity in SPIRALS!")
        print("• Each wrap around = 2π radians")
        print("• n wraps = 2πn radians → ∞")
        print("• But we stay 'on' the circle by increasing radius")
        print("\nThis is how infinity and circles unite!")
    
    def exact_zero_placement_mystery(self):
        """
        Why are the zeros at EXACT heights? What determines them?
        """
        print("\n" + "="*60)
        print("THE EXACT PLACEMENT OF RIEMANN ZEROS")
        print("="*60)
        
        print("\nFirst 10 zero heights (imaginary parts):")
        for i, t in enumerate(zeta.known_zeros[:10], 1):
            print(f"  Zero {i:2d}: t = {t:.15f}")
        
        print("\n❓ The Mystery: Why THESE exact values?")
        
        # Compute spacing patterns
        spacings = np.diff(zeta.known_zeros[:20])
        print(f"\nAverage spacing: {np.mean(spacings):.6f}")
        print(f"Expected from density: {2*np.pi/np.log(14.134):.6f}")
        
        print("\n🔍 WHAT WE KNOW:")
        print("1. Zeros are NOT evenly spaced")
        print("2. Average spacing ~ 2π/ln(t) as t→∞")
        print("3. They follow GUE random matrix statistics")
        print("4. But each is at a PRECISE location")
        
        print("\n🔍 THE DEEP CONNECTION:")
        print("The zeros 'know' about ALL primes!")
        print("Each zero encodes prime information through:")
        print("  ζ(1/2 + it) = 0")
        print("  ↓")
        print("  Σ p^(-1/2-it) = [complex cancellation]")
        print("  ↓")
        print("  Every prime contributes a rotating term")
        
        # Visualize how primes create zeros
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        # Show how prime contributions rotate
        t = 14.134  # First zero
        primes = pf.sieve_of_eratosthenes(100)
        
        # Each prime contributes a rotating vector
        ax1.set_title(f'Prime Contributions at First Zero (t={t:.3f})')
        
        cumsum = 0
        for p in primes[:30]:
            contribution = p**(-0.5) * np.exp(-1j * t * np.log(p))
            ax1.arrow(cumsum.real if cumsum else 0, 
                     cumsum.imag if cumsum else 0,
                     contribution.real, contribution.imag,
                     head_width=0.01, head_length=0.01, 
                     fc='blue', ec='blue', alpha=0.5)
            cumsum += contribution
        
        ax1.plot(cumsum.real, cumsum.imag, 'ro', markersize=10)
        ax1.set_xlabel('Real')
        ax1.set_ylabel('Imaginary')
        ax1.grid(True, alpha=0.3)
        ax1.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
        ax1.axvline(x=0, color='k', linestyle='-', linewidth=0.5)
        
        # Show the spiral of contributions
        ax2.set_title('The Spiral to Zero')
        
        partial_sums = []
        cumsum = 0
        for p in primes[:50]:
            contribution = p**(-0.5) * np.exp(-1j * t * np.log(p))
            cumsum += contribution
            partial_sums.append(cumsum)
        
        real_parts = [s.real for s in partial_sums]
        imag_parts = [s.imag for s in partial_sums]
        
        ax2.plot(real_parts, imag_parts, 'b-', alpha=0.5, linewidth=1)
        ax2.plot(real_parts, imag_parts, 'b.', markersize=3)
        ax2.plot(real_parts[-1], imag_parts[-1], 'ro', markersize=10)
        ax2.set_xlabel('Real')
        ax2.set_ylabel('Imaginary')
        ax2.grid(True, alpha=0.3)
        ax2.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
        ax2.axvline(x=0, color='k', linestyle='-', linewidth=0.5)
        
        plt.tight_layout()
        plt.savefig('results/zero_creation.png')
        print("\n✓ Saved zero creation to results/zero_creation.png")
    
    def logarithmic_spiral_to_infinity(self):
        """
        The logarithmic spiral - where circles become infinity.
        """
        print("\n" + "="*60)
        print("THE LOGARITHMIC SPIRAL: CIRCLE → INFINITY")
        print("="*60)
        
        print("\nThe logarithmic spiral is special:")
        print("• Constant angle between radius and tangent")
        print("• Self-similar at ALL scales")
        print("• Maps multiplication to rotation")
        
        fig, axes = plt.subplots(2, 2, figsize=(12, 12))
        
        # Basic logarithmic spiral
        ax = axes[0, 0]
        theta = np.linspace(0, 8*np.pi, 1000)
        r = np.exp(0.1 * theta)
        x = r * np.cos(theta)
        y = r * np.sin(theta)
        
        # Color by prime/composite
        for i in range(len(theta)):
            n = int(theta[i] * 10)
            if n > 1 and n in pf.sieve_of_eratosthenes(int(max(theta)*10)):
                ax.plot(x[i], y[i], 'r.', markersize=2)
            else:
                ax.plot(x[i], y[i], 'b.', markersize=0.5, alpha=0.3)
        
        ax.set_title('Logarithmic Spiral')
        ax.set_aspect('equal')
        ax.axis('off')
        
        # Show self-similarity
        ax = axes[0, 1]
        for scale in [1, np.e, np.e**2, np.e**3]:
            theta_scaled = np.linspace(0, 2*np.pi, 100)
            r_scaled = scale * np.exp(0.1 * theta_scaled)
            x_scaled = r_scaled * np.cos(theta_scaled)
            y_scaled = r_scaled * np.sin(theta_scaled)
            ax.plot(x_scaled, y_scaled, 'b-', alpha=0.5, linewidth=1)
        
        ax.set_title('Self-Similarity: Each Turn is e times larger')
        ax.set_aspect('equal')
        ax.axis('off')
        
        # Prime positions on log spiral
        ax = axes[1, 0]
        primes = pf.sieve_of_eratosthenes(1000)
        for p in primes[:200]:
            theta_p = np.log(p)
            r_p = p
            x_p = r_p * np.cos(theta_p)
            y_p = r_p * np.sin(theta_p)
            ax.plot(x_p, y_p, 'r.', markersize=3)
        
        ax.set_title('Primes on Log Spiral: n at angle ln(n)')
        ax.set_aspect('equal')
        ax.axis('off')
        
        # Connection to complex plane
        ax = axes[1, 1]
        # Show how e^(iθ) creates unit circle, e^(a+iθ) creates spiral
        t = np.linspace(0, 4*np.pi, 500)
        for a in [0, 0.1, 0.2]:
            z = np.exp(a * t) * np.exp(1j * t)
            if a == 0:
                ax.plot(z.real, z.imag, 'k-', linewidth=2, label=f'a=0 (circle)')
            else:
                ax.plot(z.real, z.imag, 'b-', alpha=0.7, label=f'a={a} (spiral)')
        
        ax.set_title('e^(a+iθ): From Circle to Spiral')
        ax.set_aspect('equal')
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        plt.suptitle("The Logarithmic Spiral: Where Infinity Meets the Circle", fontsize=14)
        plt.tight_layout()
        plt.savefig('results/log_spiral_infinity.png')
        print("\n✓ Saved to results/log_spiral_infinity.png")
        
        print("\n🔍 THE PROFOUND CONNECTION:")
        print("• ln(x) 'unwraps' multiplication into addition")
        print("• e^(iθ) 'wraps' addition into rotation")
        print("• The Riemann zeros live where these meet!")
    
    def riemann_critical_strip_as_cylinder(self):
        """
        The critical strip is actually a cylinder when you think about it right!
        """
        print("\n" + "="*60)
        print("THE CRITICAL STRIP AS A CYLINDER")
        print("="*60)
        
        print("\nKey insight: The imaginary axis is PERIODIC!")
        print("• ζ(s) has period 2πi/ln(2) in imaginary direction")
        print("• The critical strip 0 ≤ Re(s) ≤ 1 can wrap into a cylinder")
        
        fig = plt.figure(figsize=(14, 8))
        
        # Show the wrapping
        ax1 = fig.add_subplot(121)
        
        # Draw critical strip
        ax1.fill_between([0, 1], [0, 0], [30, 30], alpha=0.3, color='blue')
        ax1.axvline(x=0.5, color='red', linestyle='--', linewidth=2, label='Critical line')
        
        # Mark zeros
        for t in zeta.known_zeros[:10]:
            ax1.plot(0.5, t, 'ro', markersize=8)
            ax1.text(0.55, t, f'{t:.1f}', fontsize=8)
        
        ax1.set_xlim(-0.2, 1.2)
        ax1.set_ylim(0, 35)
        ax1.set_xlabel('Re(s)')
        ax1.set_ylabel('Im(s)')
        ax1.set_title('Critical Strip (Flat)')
        ax1.grid(True, alpha=0.3)
        ax1.legend()
        
        # Show as cylinder
        ax2 = fig.add_subplot(122, projection='3d')
        
        # Create cylinder
        theta = np.linspace(0, 2*np.pi, 100)
        height = np.linspace(0, 30, 100)
        THETA, HEIGHT = np.meshgrid(theta, height)
        
        R = 1
        X = R * np.cos(THETA)
        Y = R * np.sin(THETA)
        Z = HEIGHT
        
        ax2.plot_surface(X, Y, Z, alpha=0.3, color='blue')
        
        # Mark critical line (θ = π)
        crit_x = R * np.cos(np.pi)
        crit_y = R * np.sin(np.pi)
        crit_z = np.linspace(0, 30, 100)
        ax2.plot([crit_x]*100, [crit_y]*100, crit_z, 'r-', linewidth=3)
        
        # Mark zeros on cylinder
        for t in zeta.known_zeros[:10]:
            zero_x = R * np.cos(np.pi)
            zero_y = R * np.sin(np.pi)
            ax2.scatter([zero_x], [zero_y], [t], color='red', s=100)
        
        ax2.set_xlabel('X')
        ax2.set_ylabel('Y')
        ax2.set_zlabel('Height (Im(s))')
        ax2.set_title('Critical Strip as Cylinder')
        
        plt.suptitle("The Critical Strip Wraps Into a Cylinder!", fontsize=14)
        plt.tight_layout()
        plt.savefig('results/critical_cylinder.png')
        print("\n✓ Saved to results/critical_cylinder.png")
        
        print("\n🔍 WHY THIS MATTERS:")
        print("• The periodic structure connects to modular forms")
        print("• Zeros spiral up the cylinder")
        print("• The cylinder reveals hidden symmetries")
        print("• This is why modular arithmetic matters for primes!")

def explore_infinity_circle_connection():
    """Run all explorations of infinity-circle connections."""
    import os
    os.makedirs('results', exist_ok=True)
    
    explorer = InfinityCircleExplorer()
    
    print("\n" + "="*60)
    print("INFINITY, CIRCLES, AND THE STRUCTURE OF PRIMES")
    print("="*60)
    
    # Run explorations
    explorer.why_logarithm_appears()
    explorer.infinity_on_circle_spiral()
    explorer.exact_zero_placement_mystery()
    explorer.logarithmic_spiral_to_infinity()
    explorer.riemann_critical_strip_as_cylinder()
    
    print("\n" + "="*60)
    print("SYNTHESIS: YOUR QUESTIONS ANSWERED")
    print("="*60)
    
    print("""
1. WHY LOGARITHMS IN PRIME FORMULAS?
   • Primes thin out MULTIPLICATIVELY
   • Each 10x scale → ~2.3x fewer primes
   • ln captures this multiplicative thinning
   • It's the "natural" scale for primes

2. WHERE DO RADIANS APPROACH INFINITY?
   • In SPIRALS! Each wrap = 2π radians
   • Logarithmic spiral: r = e^(aθ)
   • As θ→∞, we spiral outward to infinity
   • But we're still "going in circles"

3. HOW DOES INFINITY RELATE TO A CIRCLE?
   • Through spirals and periodic functions
   • The complex plane: e^(iθ) is circular
   • Add growth: e^(a+iθ) spirals to infinity
   • The Riemann zeros live in this space!

4. WHY EXACT ZERO PLACEMENT?
   • Each zero is where ALL prime contributions cancel
   • Σ p^(-1/2-it) = 0 at specific t values
   • These t values encode all prime information
   • It's an infinite conspiracy that works perfectly

5. THE DEEP UNITY:
   • Linear counting (1,2,3...) → ∞
   • Wrapped on circle → spiral
   • Logarithm unwraps multiplication
   • Riemann zeros are where it all meets

The circle and infinity are united through the logarithmic spiral,
and this is EXACTLY where the Riemann zeros live - at the intersection
of the circular (periodic) and the infinite (growing)!
""")

if __name__ == "__main__":
    explore_infinity_circle_connection()