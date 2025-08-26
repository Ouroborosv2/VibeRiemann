# Experiments Folder

## Purpose

This is your playground for testing ideas, exploring patterns, and experimenting with prime number mathematics. Nothing here affects the core framework - feel free to break things, test wild hypotheses, and learn by doing!

## Structure

```
experiments/
├── README.md                    # This file
├── experiment_template.py       # Template for new experiments
├── playground.py               # Quick scratch file for testing
├── hypothesis_tests/           # Test specific mathematical hypotheses
│   ├── twin_prime_patterns.py
│   ├── gap_distributions.py
│   └── zero_correlations.py
├── data_exploration/          # Explore prime data patterns
│   ├── large_scale_analysis.py
│   ├── pattern_finder.py
│   └── statistical_tests.py
├── formula_experiments/       # Play with approximation formulas
│   ├── custom_approximations.py
│   ├── formula_combinations.py
│   └── error_analysis.py
├── visualizations/           # Custom visualization experiments
│   ├── alternative_plots.py
│   └── interactive_explorers.py
└── results/                 # Save interesting findings
    ├── findings.md
    └── plots/
```

## How to Use

### 1. Quick Testing
```python
# Use playground.py for quick tests
cd experiments
python3 playground.py
```

### 2. Structured Experiments
```python
# Copy the template
cp experiment_template.py my_hypothesis.py
# Edit and run your experiment
python3 my_hypothesis.py
```

### 3. Import Core Without Modifying
```python
import sys
sys.path.append('..')
from core.fundamentals import PrimeFundamentals
from core.counting import PrimeCounter
# Now use core functions freely
```

## Experiment Ideas

### Beginner
- [ ] Find patterns in prime gaps
- [ ] Test if certain formulas work better in specific ranges
- [ ] Explore twin prime distribution
- [ ] Graph prime density in different bases

### Intermediate
- [ ] Create your own approximation formula
- [ ] Analyze correlation between zeros and error peaks
- [ ] Test Goldbach's conjecture for small numbers
- [ ] Explore prime races (4n+1 vs 4n+3)

### Advanced
- [ ] Implement alternative primality tests
- [ ] Explore connections to random matrix theory
- [ ] Test modifications to the Riemann hypothesis
- [ ] Analyze higher-order error terms

## Guidelines

1. **Document Your Thinking**: Add comments explaining your hypothesis
2. **Save Interesting Results**: Use the results/ folder
3. **Share Findings**: Update findings.md with discoveries
4. **Break Things**: Don't worry about perfect code here
5. **Ask "What If?"**: Test counterintuitive ideas

## Current Experiments

### Active
- [ ] Your first experiment here!

### Completed
- [ ] (Results will be logged here)

## Tips

- Use `%time` in IPython to measure performance
- Save plots with descriptive names
- Keep a log of what you've tried
- Compare your results with core framework
- Don't hesitate to test "silly" ideas - they sometimes lead to insights!

## Remember

> "The way to have good ideas is to have lots of ideas and throw away the bad ones." - Linus Pauling

This is your space to have lots of ideas about primes!