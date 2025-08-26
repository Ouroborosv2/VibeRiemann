# Setup Instructions - Prime Number Exploration Framework

## Quick Setup (Recommended)

Run these commands to set up a clean virtual environment:

```bash
# 1. Navigate to project directory
cd /home/light1/claude-code-workspace/Primes

# 2. Run the setup script
./setup.sh

# 3. Activate the virtual environment
source venv/bin/activate

# 4. Test the installation
python3 explore_primes.py
```

## Manual Setup

If you prefer to set up manually:

```bash
# 1. Create virtual environment
python3 -m venv venv

# 2. Activate it
source venv/bin/activate

# 3. Upgrade pip
pip install --upgrade pip

# 4. Install requirements
pip install -r requirements.txt

# 5. Create data directories
mkdir -p data/primes
```

## Resolving Conflicts

The virtual environment approach solves several issues:
- **NumPy version conflicts**: We use NumPy 1.24.3 for compatibility
- **Matplotlib conflicts**: Clean install avoids system vs pip conflicts
- **Dependency isolation**: No interference with system packages

## Testing Your Installation

After setup, test each component:

```python
# Test basic imports
python3 -c "import numpy; import matplotlib.pyplot as plt; print('Basic imports OK')"

# Test prime calculations
python3 -c "from core.fundamentals import PrimeFundamentals; pf = PrimeFundamentals(); print(f'Primes up to 100: {len(pf.sieve_of_eratosthenes(100))}')"

# Test visualizations (without display)
python3 -c "import matplotlib; matplotlib.use('Agg'); from visualizations.riemann_plots import RiemannHypothesisVisualizer; print('Visualization imports OK')"
```

## Common Issues and Solutions

### Issue 1: "numpy.core.multiarray failed to import"
**Solution**: This is why we use venv! Make sure you've activated it:
```bash
source venv/bin/activate
```

### Issue 2: "Unable to import Axes3D"
**Solution**: Matplotlib version conflict. The venv installation fixes this.

### Issue 3: Permission denied on setup.sh
**Solution**: Make it executable:
```bash
chmod +x setup.sh
```

### Issue 4: Virtual environment not working
**Solution**: Ensure you have python3-venv installed:
```bash
sudo apt-get install python3-venv
```

## Running Visualizations

Once setup is complete:

```bash
# Make sure venv is activated
source venv/bin/activate

# Run the visualization suite
python3 visualizations/riemann_plots.py

# Or run the main explorer
python3 explore_primes.py
```

## Deactivating the Environment

When you're done working:
```bash
deactivate
```

## GPU Acceleration (Optional)

For large computations with your RTX 4090:
```bash
# Install CUDA-enabled libraries (optional)
pip install cupy-cuda11x  # For GPU-accelerated NumPy operations
```

## Project Structure Reminder

```
Primes/
├── venv/                 # Virtual environment (created by setup)
├── core/                 # Computational modules
├── visualizations/       # Plotting tools
├── data/primes/         # Cached prime data
├── explore_primes.py    # Main interactive script
├── requirements.txt     # Python dependencies
└── setup.sh            # Setup script
```

## Next Steps

1. Run the interactive explorer: `python3 explore_primes.py`
2. Create visualizations: `python3 visualizations/riemann_plots.py`
3. Explore the notebooks (if using Jupyter)
4. Experiment with large prime calculations using your GPU

## Important Notes

- **Always use the virtual environment** to avoid conflicts
- **The first run** may be slow as it builds prime caches
- **Large computations** (>10^7) will benefit from GPU acceleration
- **Visualizations** are saved as PNG files in the current directory