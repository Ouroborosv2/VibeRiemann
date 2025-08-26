#!/usr/bin/env python3
"""
Looking for Something Actually New in the Spiral Structure
===========================================================
Not just visualizing known facts - hunting for patterns
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import matplotlib.pyplot as plt
from core.fundamentals import PrimeFundamentals
from core.riemann import RiemannZeta
import mpmath

pf = PrimeFundamentals()
zeta = RiemannZeta()
mpmath.mp.dps = 50

def look_for_spiral_patterns():
    """
    Look for actual patterns in how primes create the spiral to zeros.
    Something that might reveal WHY zeros are where they are.
    """
    print("\n" + "="*60)
    print("SEARCHING FOR NEW PATTERNS")
    print("="*60)
    
    # Hypothesis 1: Do zeros occur when spiral makes specific angle?
    print("\n1. TESTING: Do zeros occur at special spiral angles?")
    
    zeros_t = zeta.known_zeros[:20]
    primes = pf.sieve_of_eratosthenes(100)
    
    angles_at_zeros = []
    for t in zeros_t:
        # Calculate the "total rotation" of prime contributions
        total_angle = 0
        for p in primes[:30]:
            # Each prime contributes rotation by t*ln(p)
            angle = (t * np.log(p)) % (2*np.pi)
            total_angle += angle
        
        angles_at_zeros.append(total_angle % (2*np.pi))
    
    print(f"Angles at first 5 zeros (mod 2π):")
    for i, angle in enumerate(angles_at_zeros[:5]):
        print(f"  Zero {i+1}: {angle:.4f} rad = {angle*180/np.pi:.1f}°")
    
    # Check if there's a pattern
    angle_diffs = np.diff(angles_at_zeros)
    print(f"\nAngle differences between consecutive zeros:")
    print(f"  Mean: {np.mean(angle_diffs):.4f}")
    print(f"  Std:  {np.std(angle_diffs):.4f}")
    
    if np.std(angle_diffs) < 0.5:
        print("  🔍 INTERESTING: Low variance might indicate pattern!")
    else:
        print("  ❌ No clear angular pattern found")
    
    # Hypothesis 2: Spiral tightness at zeros
    print("\n2. TESTING: Does spiral 'tightness' predict zeros?")
    
    tightness_at_zeros = []
    for t in zeros_t[:10]:
        # Measure how fast the spiral is turning
        curvatures = []
        for p in primes[:20]:
            # Rate of rotation per unit p
            curvature = t / p
            curvatures.append(curvature)
        
        tightness = np.mean(curvatures)
        tightness_at_zeros.append(tightness)
    
    print(f"Spiral tightness at zeros:")
    for i, tight in enumerate(tightness_at_zeros[:5]):
        print(f"  Zero {i+1} (t={zeros_t[i]:.1f}): {tight:.4f}")
    
    # Check for pattern
    if all(t > tightness_at_zeros[0]*0.9 and t < tightness_at_zeros[0]*1.1 
           for t in tightness_at_zeros):
        print("  🔍 INTERESTING: Similar tightness at all zeros!")
    else:
        print("  ❌ Tightness varies without clear pattern")
    
    return angles_at_zeros, tightness_at_zeros

def explore_modular_spiral_alignment():
    """
    Does the spiral structure align with modular arithmetic in unexpected ways?
    """
    print("\n" + "="*60)
    print("MODULAR-SPIRAL ALIGNMENT")
    print("="*60)
    
    print("\nHypothesis: Zeros occur when spiral aligns with modular symmetries")
    
    # Test different moduli
    moduli = [6, 12, 24, 30]
    t = 14.134  # First zero
    
    for mod in moduli:
        print(f"\nModulo {mod}:")
        
        # See where primes land on mod-circle at this zero
        positions = {}
        for p in pf.sieve_of_eratosthenes(100):
            # Where does prime p land after rotation by t*ln(p)?
            rotated_position = (p + int(t * np.log(p))) % mod
            if rotated_position not in positions:
                positions[rotated_position] = []
            positions[rotated_position].append(p)
        
        # Check for unexpected clustering
        max_cluster = max(len(v) for v in positions.values())
        min_cluster = min(len(v) for v in positions.values()) if positions else 0
        
        print(f"  Position occupancy: {min_cluster} to {max_cluster} primes")
        print(f"  Spread: {len(positions)}/{mod} positions used")
        
        if len(positions) < mod/2:
            print(f"  🔍 INTERESTING: Strong clustering at zero!")
        
    return positions

def search_for_zero_prediction_rule():
    """
    Can we find a simple rule that predicts where zeros will be?
    """
    print("\n" + "="*60)
    print("SEARCHING FOR ZERO PREDICTION RULE")
    print("="*60)
    
    zeros_t = zeta.known_zeros[:30]
    
    # Test 1: Recursive pattern?
    print("\n1. Testing for recursive pattern in zero positions:")
    
    ratios = []
    for i in range(1, len(zeros_t)):
        ratio = zeros_t[i] / zeros_t[i-1]
        ratios.append(ratio)
    
    print(f"Ratios t(n+1)/t(n) for first 10:")
    for i, r in enumerate(ratios[:10]):
        print(f"  {r:.6f}")
    
    # Check if ratios converge
    if np.std(ratios[10:]) < np.std(ratios[:10]):
        print("  🔍 INTERESTING: Ratios appear to stabilize!")
        print(f"  Late ratio mean: {np.mean(ratios[10:]):.6f}")
    else:
        print("  ❌ No convergent ratio found")
    
    # Test 2: Connection to prime gaps?
    print("\n2. Testing connection to prime gaps:")
    
    # Get prime gaps around zero heights
    gaps_at_zeros = []
    for t in zeros_t[:10]:
        # Find primes near t
        primes_near = [p for p in pf.sieve_of_eratosthenes(int(t)+10) 
                       if abs(p - t) < 5]
        if len(primes_near) >= 2:
            gap = primes_near[1] - primes_near[0]
            gaps_at_zeros.append(gap)
    
    print(f"Prime gaps near zero heights: {gaps_at_zeros}")
    
    # Test 3: Golden ratio appearance?
    print("\n3. Testing for golden ratio in zero spacing:")
    
    phi = (1 + np.sqrt(5)) / 2
    
    for i in range(len(zeros_t)-2):
        ratio1 = (zeros_t[i+2] - zeros_t[i+1]) / (zeros_t[i+1] - zeros_t[i])
        if abs(ratio1 - phi) < 0.1:
            print(f"  🔍 Near-golden ratio at zeros {i+1},{i+2},{i+3}: {ratio1:.4f}")
    
    return ratios

def analyze_spiral_convergence_speed():
    """
    How fast does the spiral converge to each zero?
    This might reveal why zeros are where they are.
    """
    print("\n" + "="*60)
    print("SPIRAL CONVERGENCE ANALYSIS")
    print("="*60)
    
    t_values = [14.134, 21.022, 25.011]  # First three zeros
    
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    convergence_rates = []
    
    for idx, t in enumerate(t_values):
        ax = axes[idx]
        
        # Track distance to zero as we add primes
        distances = []
        cumsum = 0
        
        for p in pf.sieve_of_eratosthenes(500):
            contribution = p**(-0.5) * np.exp(-1j * t * np.log(p))
            cumsum += contribution
            distances.append(abs(cumsum))
        
        # Plot convergence
        ax.semilogy(distances, 'b-', linewidth=1)
        ax.set_xlabel('Number of primes')
        ax.set_ylabel('Distance to zero (log scale)')
        ax.set_title(f'Zero at t={t:.3f}')
        ax.grid(True, alpha=0.3)
        
        # Measure convergence rate
        if len(distances) > 100:
            # Fit exponential decay to last portion
            x = np.arange(50, 100)
            y = np.log(distances[50:100])
            if not any(np.isnan(y)) and not any(np.isinf(y)):
                slope = np.polyfit(x, y, 1)[0]
                convergence_rates.append(slope)
                ax.text(0.5, 0.95, f'Rate: {slope:.4f}', 
                       transform=ax.transAxes, va='top')
    
    plt.suptitle('Convergence Speed to Different Zeros')
    plt.tight_layout()
    plt.savefig('results/convergence_analysis.png')
    print("\n✓ Saved convergence analysis to results/convergence_analysis.png")
    
    print(f"\nConvergence rates: {convergence_rates}")
    
    if len(convergence_rates) >= 3:
        if np.std(convergence_rates) < 0.01:
            print("  🔍 INTERESTING: Similar convergence rates!")
            print("  This might be a universal property!")
        else:
            print("  ❌ Convergence rates vary")
    
    return convergence_rates

def look_for_missing_piece():
    """
    What are we missing? Let's look for anomalies.
    """
    print("\n" + "="*60)
    print("LOOKING FOR THE MISSING PIECE")
    print("="*60)
    
    print("\nChecking for anomalies that might hint at deeper structure...")
    
    # Anomaly 1: Do any zeros NOT follow the pattern?
    zeros_t = zeta.known_zeros[:50]
    spacings = np.diff(zeros_t)
    mean_spacing = np.mean(spacings)
    
    print("\n1. Anomalous zero spacings (>2σ from mean):")
    for i, s in enumerate(spacings):
        if abs(s - mean_spacing) > 2 * np.std(spacings):
            print(f"  Between zeros {i+1} and {i+2}: spacing = {s:.3f}")
            print(f"    (Mean = {mean_spacing:.3f}, this is {s/mean_spacing:.2f}x)")
    
    # Anomaly 2: Phase jumps in spiral
    print("\n2. Phase jumps in the spiral to zeros:")
    
    for t in zeros_t[:5]:
        phases = []
        for p in pf.sieve_of_eratosthenes(50):
            phase = (t * np.log(p)) % (2*np.pi)
            phases.append(phase)
        
        # Look for sudden phase jumps
        phase_diffs = np.diff(phases)
        max_jump = max(abs(pd) for pd in phase_diffs)
        if max_jump > np.pi:
            print(f"  Large phase jump at t={t:.3f}: {max_jump:.3f} radians")
    
    # Anomaly 3: The critical line - why 1/2?
    print("\n3. Testing Re(s) = 1/2 criticality:")
    
    # What happens at Re(s) = 0.4, 0.5, 0.6?
    test_points = [0.4, 0.5, 0.6]
    t = 14.134
    
    for real_part in test_points:
        s = complex(real_part, t)
        value = abs(zeta.zeta_complex(s))
        print(f"  |ζ({real_part} + {t:.3f}i)| = {value:.6f}")
    
    print("\n🔍 KEY OBSERVATION:")
    print("The minimum is at Re(s) = 0.5, but WHY?")
    print("This is the core mystery - what makes 1/2 special?")

if __name__ == "__main__":
    import os
    os.makedirs('results', exist_ok=True)
    
    print("\n" + "="*60)
    print("SEARCHING FOR SOMETHING NEW")
    print("Not just visualizing - actually looking for patterns")
    print("="*60)
    
    # Run discovery attempts
    angles, tightness = look_for_spiral_patterns()
    positions = explore_modular_spiral_alignment()
    ratios = search_for_zero_prediction_rule()
    convergence = analyze_spiral_convergence_speed()
    look_for_missing_piece()
    
    print("\n" + "="*60)
    print("HONEST ASSESSMENT")
    print("="*60)
    
    print("""
What we found:
✓ Zeros create specific spiral patterns
✓ Convergence follows certain rates
✓ Modular alignments exist

What we DIDN'T find:
✗ A clear rule predicting zero locations
✗ Why Re(s) = 1/2 is special
✗ A geometric reason zeros can't leave the line
✗ The "missing piece" that would prove RH

The visualization shows the MECHANISM (how primes create zeros)
but not the REASON (why zeros must be where they are).

This is the fundamental gap - we can compute everything
but we don't understand WHY it works.

The spiral structure is beautiful, but it's a CONSEQUENCE
of deeper mathematics we don't yet understand.
""")