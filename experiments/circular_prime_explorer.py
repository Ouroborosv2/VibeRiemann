#!/usr/bin/env python3
"""
Primes on Circles, Spheres, and Other Geometries
=================================================
How do primes behave when we wrap the number line?
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from core.fundamentals import PrimeFundamentals

pf = PrimeFundamentals()

class CircularPrimeExplorer:
    """Explore primes in circular and spherical geometries."""
    
    def __init__(self):
        self.primes = set(pf.sieve_of_eratosthenes(10000))
    
    def primes_on_circle(self, modulus=6):
        """
        Place numbers on a circle (mod n arithmetic).
        This reveals striking patterns!
        """
        print("\n" + "="*60)
        print(f"PRIMES ON A CIRCLE (mod {modulus})")
        print("="*60)
        
        # Count where primes land
        positions = {i: [] for i in range(modulus)}
        
        for p in sorted(list(self.primes))[:100]:
            positions[p % modulus].append(p)
        
        print(f"\nWhere primes land on a {modulus}-hour clock:")
        for pos, primes_at_pos in positions.items():
            count = len(primes_at_pos)
            print(f"  Position {pos}: {count} primes")
            if primes_at_pos[:5]:
                print(f"    First few: {primes_at_pos[:5]}")
        
        # Visualize on circle
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 7))
        
        # Left: Show all positions
        theta = np.linspace(0, 2*np.pi, modulus, endpoint=False)
        
        for i in range(modulus):
            x = np.cos(theta[i])
            y = np.sin(theta[i])
            count = len(positions[i])
            
            # Size proportional to count
            size = 100 + count * 20
            color = 'red' if count > 0 else 'lightgray'
            alpha = min(1.0, 0.3 + count/20)
            
            ax1.scatter(x, y, s=size, c=color, alpha=alpha)
            ax1.text(x*1.15, y*1.15, str(i), ha='center', va='center', fontsize=12)
            ax1.text(x*0.7, y*0.7, f"{count}", ha='center', va='center', fontsize=10)
        
        ax1.set_xlim(-1.5, 1.5)
        ax1.set_ylim(-1.5, 1.5)
        ax1.set_aspect('equal')
        ax1.set_title(f'Prime Distribution mod {modulus}')
        ax1.axis('off')
        
        # Right: Show prime spiral
        limit = 1000
        for n in range(2, limit):
            angle = 2 * np.pi * n / modulus
            radius = np.sqrt(n)
            x = radius * np.cos(angle)
            y = radius * np.sin(angle)
            
            if n in self.primes:
                ax2.plot(x, y, 'r.', markersize=2)
            else:
                ax2.plot(x, y, 'b.', markersize=0.5, alpha=0.3)
        
        ax2.set_title(f'Prime Spiral (mod {modulus})')
        ax2.set_aspect('equal')
        ax2.axis('off')
        
        plt.suptitle(f"Primes on Circles: Modulo {modulus} Structure", fontsize=14)
        plt.tight_layout()
        plt.savefig(f'results/primes_circle_mod{modulus}.png')
        print(f"\n✓ Saved visualization to results/primes_circle_mod{modulus}.png")
        
        # Key insight
        print("\n🔍 KEY INSIGHT:")
        if modulus == 6:
            print("All primes > 3 are at positions 1 or 5 (mod 6)")
            print("This is because positions 0,2,3,4 are always composite!")
            print("0 mod 6: divisible by 6")
            print("2 mod 6: divisible by 2") 
            print("3 mod 6: divisible by 3")
            print("4 mod 6: divisible by 2")
        
        return positions
    
    def ulam_spiral_revelation(self, size=200):
        """
        The famous Ulam spiral - primes form diagonal patterns!
        """
        print("\n" + "="*60)
        print("ULAM SPIRAL - PRIMES FORM DIAGONALS")
        print("="*60)
        
        print("\nArranging numbers in a spiral from center outward...")
        
        # Create Ulam spiral
        spiral = np.zeros((size, size))
        x, y = size // 2, size // 2
        dx, dy = 0, -1
        
        for i in range(1, size * size + 1):
            if (-size//2 < x <= size//2) and (-size//2 < y <= size//2):
                spiral[y + size//2 - 1, x + size//2 - 1] = i
                
            if x == y or (x < 0 and x == -y) or (x > 0 and x == 1-y):
                dx, dy = -dy, dx
            x, y = x + dx, y + dy
        
        # Mark primes
        prime_spiral = np.zeros_like(spiral)
        for i in range(size):
            for j in range(size):
                if spiral[i, j] in self.primes:
                    prime_spiral[i, j] = 1
        
        # Visualize
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 7))
        
        # Full spiral
        ax1.imshow(prime_spiral, cmap='hot', interpolation='nearest')
        ax1.set_title('Ulam Spiral - Primes in White')
        ax1.axis('off')
        
        # Zoom to center
        center_size = 50
        center = size // 2
        zoom = prime_spiral[center-center_size:center+center_size,
                          center-center_size:center+center_size]
        ax2.imshow(zoom, cmap='hot', interpolation='nearest')
        ax2.set_title('Zoom to Center - Diagonal Patterns!')
        ax2.axis('off')
        
        plt.suptitle("Ulam Spiral: Primes Form Mysterious Diagonals", fontsize=14)
        plt.tight_layout()
        plt.savefig('results/ulam_spiral.png')
        print("\n✓ Saved Ulam spiral to results/ulam_spiral.png")
        
        print("\n🔍 DISCOVERY:")
        print("Primes tend to align on diagonals!")
        print("Some diagonals are prime-rich (like 4n² + 2n + 41)")
        print("This was discovered by doodling during a boring talk!")
        
        return prime_spiral
    
    def primes_on_sphere(self, n_primes=500):
        """
        Map primes onto a sphere using various projections.
        """
        print("\n" + "="*60)
        print("PRIMES ON A SPHERE")
        print("="*60)
        
        prime_list = sorted(list(self.primes))[:n_primes]
        
        fig = plt.figure(figsize=(15, 10))
        
        # Method 1: Spiral on sphere
        ax1 = fig.add_subplot(231, projection='3d')
        
        # Golden angle spiral
        golden_angle = np.pi * (3 - np.sqrt(5))  # Golden angle
        
        points = []
        for i, p in enumerate(prime_list):
            theta = golden_angle * p
            phi = np.arccos(1 - 2 * i / n_primes)
            
            x = np.sin(phi) * np.cos(theta)
            y = np.sin(phi) * np.sin(theta)
            z = np.cos(phi)
            points.append((x, y, z))
            
            ax1.scatter(x, y, z, c='red', s=5)
        
        ax1.set_title('Primes on Sphere (Golden Spiral)')
        ax1.set_box_aspect([1,1,1])
        
        # Method 2: Latitude/Longitude based on prime properties
        ax2 = fig.add_subplot(232, projection='3d')
        
        for p in prime_list[:200]:
            # Map prime to spherical coords
            theta = 2 * np.pi * (p % 30) / 30  # Longitude from mod 30
            phi = np.pi * (p % 17) / 17  # Latitude from mod 17
            
            x = np.sin(phi) * np.cos(theta)
            y = np.sin(phi) * np.sin(theta)
            z = np.cos(phi)
            
            ax2.scatter(x, y, z, c='blue', s=5)
        
        ax2.set_title('Primes mod (30,17) → Sphere')
        ax2.set_box_aspect([1,1,1])
        
        # Method 3: Riemann sphere (complex plane to sphere)
        ax3 = fig.add_subplot(233, projection='3d')
        
        for p in prime_list[:200]:
            # Treat prime as point in complex plane
            z_complex = p * np.exp(2j * np.pi * p / 10)
            
            # Stereographic projection to sphere
            x_c = z_complex.real
            y_c = z_complex.imag
            denom = 1 + x_c**2 + y_c**2
            
            x = 2 * x_c / denom
            y = 2 * y_c / denom
            z = (x_c**2 + y_c**2 - 1) / denom
            
            ax3.scatter(x, y, z, c='green', s=5)
        
        ax3.set_title('Riemann Sphere Projection')
        ax3.set_box_aspect([1,1,1])
        
        # Method 4: Torus embedding
        ax4 = fig.add_subplot(234, projection='3d')
        
        for p in prime_list[:300]:
            # Map to torus
            theta = 2 * np.pi * p / 30
            phi = 2 * np.pi * p / 7
            
            R = 3  # Major radius
            r = 1  # Minor radius
            
            x = (R + r * np.cos(phi)) * np.cos(theta)
            y = (R + r * np.cos(phi)) * np.sin(theta)
            z = r * np.sin(phi)
            
            ax4.scatter(x, y, z, c='purple', s=5)
        
        ax4.set_title('Primes on Torus')
        ax4.set_box_aspect([1,1,1])
        
        # Method 5: Gauss clock
        ax5 = fig.add_subplot(235)
        
        # Complex unit roots
        n = 24
        for k in range(n):
            angle = 2 * np.pi * k / n
            x = np.cos(angle)
            y = np.sin(angle)
            
            # Count primes ≡ k (mod n)
            count = sum(1 for p in prime_list if p % n == k)
            
            color = 'red' if count > 0 else 'gray'
            size = 50 + count * 10
            
            ax5.scatter(x, y, s=size, c=color, alpha=0.6)
            ax5.text(x*1.2, y*1.2, str(k), ha='center', va='center')
        
        ax5.set_xlim(-1.5, 1.5)
        ax5.set_ylim(-1.5, 1.5)
        ax5.set_aspect('equal')
        ax5.set_title(f'Gauss Clock (mod {n})')
        ax5.axis('off')
        
        # Method 6: Prime gaps as radius
        ax6 = fig.add_subplot(236, projection='polar')
        
        gaps = []
        for i in range(1, min(100, len(prime_list))):
            gap = prime_list[i] - prime_list[i-1]
            gaps.append(gap)
            
            theta = 2 * np.pi * i / 100
            ax6.scatter(theta, gap, c='red', s=20)
        
        ax6.set_title('Prime Gaps in Polar')
        
        plt.suptitle("Primes in Various Geometries", fontsize=14)
        plt.tight_layout()
        plt.savefig('results/primes_on_geometries.png', dpi=100)
        print("\n✓ Saved to results/primes_on_geometries.png")
        
        return points
    
    def discover_circular_patterns(self):
        """
        Test various moduli to find patterns.
        """
        print("\n" + "="*60)
        print("DISCOVERING CIRCULAR PATTERNS")
        print("="*60)
        
        interesting_moduli = [4, 6, 8, 10, 12, 24, 30]
        
        print("\nTesting which positions primes can occupy mod n:")
        print(f"{'Mod n':<8} {'Possible positions':<30} {'Fraction'}")
        print("-" * 50)
        
        for mod in interesting_moduli:
            positions = set()
            for p in list(self.primes)[:1000]:
                if p > mod:
                    positions.add(p % mod)
            
            # Which positions are impossible?
            all_positions = set(range(mod))
            impossible = all_positions - positions
            
            fraction = len(positions) / mod
            
            print(f"{mod:<8} {str(sorted(positions)):<30} {fraction:.2%}")
            
            if impossible:
                print(f"         Never: {sorted(impossible)}")
        
        print("\n🔍 PATTERN DISCOVERED:")
        print("Primes avoid positions divisible by small primes!")
        print("mod 6: avoid 0,2,3,4 (divisible by 2 or 3)")
        print("mod 30: avoid many positions (divisible by 2,3,5)")
        print("\nThis is the 'clock arithmetic' of primes!")
    
    def gaussian_primes_complex_plane(self):
        """
        Gaussian primes - primes in the complex numbers!
        """
        print("\n" + "="*60)
        print("GAUSSIAN PRIMES (Complex Number Primes)")
        print("="*60)
        
        print("\nIn complex numbers, we have different primes!")
        print("Gaussian prime: a+bi where a²+b² is prime, or a±i, ±a+i")
        
        # Find Gaussian primes
        gaussian_primes = []
        limit = 50
        
        for a in range(-limit, limit+1):
            for b in range(-limit, limit+1):
                z = complex(a, b)
                norm = a*a + b*b
                
                # Check if Gaussian prime
                if norm == 0:
                    continue
                elif norm == 1:
                    continue  # Units
                elif a == 0:  # Pure imaginary
                    if abs(b) in self.primes and abs(b) % 4 == 3:
                        gaussian_primes.append(z)
                elif b == 0:  # Pure real
                    if abs(a) in self.primes and abs(a) % 4 == 3:
                        gaussian_primes.append(z)
                elif norm in self.primes:
                    gaussian_primes.append(z)
        
        # Visualize
        plt.figure(figsize=(10, 10))
        
        for gp in gaussian_primes:
            plt.plot(gp.real, gp.imag, 'r.', markersize=3)
        
        plt.grid(True, alpha=0.3)
        plt.xlabel('Real')
        plt.ylabel('Imaginary')
        plt.title('Gaussian Primes in Complex Plane')
        plt.axis('equal')
        plt.xlim(-limit, limit)
        plt.ylim(-limit, limit)
        
        plt.savefig('results/gaussian_primes.png')
        print("\n✓ Saved Gaussian primes to results/gaussian_primes.png")
        
        print("\n🔍 AMAZING FACT:")
        print("Regular primes split differently in complex numbers:")
        print("  5 = (2+i)(2-i) - factors in Gaussian integers!")
        print("  3 stays prime - can't be factored")
        print("This reveals hidden structure in our familiar primes!")

def explore_circular_primes():
    """Run all circular/geometric explorations."""
    import os
    os.makedirs('results', exist_ok=True)
    
    explorer = CircularPrimeExplorer()
    
    print("\n" + "="*60)
    print("PRIMES IN CIRCLES, SPHERES, AND BEYOND")
    print("="*60)
    
    # Test different moduli
    explorer.primes_on_circle(6)
    explorer.primes_on_circle(30)
    
    # Ulam spiral
    explorer.ulam_spiral_revelation()
    
    # Spherical mappings
    explorer.primes_on_sphere()
    
    # Pattern discovery
    explorer.discover_circular_patterns()
    
    # Complex plane
    explorer.gaussian_primes_complex_plane()
    
    print("\n" + "="*60)
    print("KEY DISCOVERIES ABOUT PRIMES IN CIRCLES")
    print("="*60)
    
    print("""
1. MODULAR PATTERNS (Circles):
   - Primes avoid certain positions on clock faces
   - mod 6: all primes > 3 are at 1 or 5
   - mod 30: only 8 positions possible (ϕ(30) = 8)
   - This is Dirichlet's theorem in action!

2. ULAM SPIRAL (Square to Circle):
   - Primes form diagonal patterns when spiraled
   - Some polynomials (like n² + n + 41) are prime-rich
   - Visual patterns emerge from arithmetic structure

3. SPHERICAL MAPPINGS:
   - No "natural" sphere embedding known
   - But projections reveal different aspects
   - Riemann sphere connects to complex analysis

4. GAUSSIAN PRIMES (Complex Circle):
   - Our primes split in complex numbers
   - 5 = (2+i)(2-i) but 3 stays prime
   - Forms beautiful symmetric patterns

5. THE DEEP CONNECTION:
   - Circles = modular arithmetic
   - Riemann zeta has "zeros" that spiral
   - Prime distribution connects to harmonic analysis

Your intuition about circles is RIGHT - primes have
beautiful circular/periodic structure through modular arithmetic!
""")

if __name__ == "__main__":
    explore_circular_primes()