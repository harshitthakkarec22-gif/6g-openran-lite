# 6G OPENRAN LITE - QUICK REFERENCE
# Setup completed: 2025-12-29

## System Specifications
- **CPU**: Intel Core i5-1035G1 @ 1.00GHz (8 cores)
- **RAM**: 7.45 GB total, ~3GB available
- **OS**: Linux 6.8.0-90-generic
- **Python**: 3.10.12
- **PyTorch**: 2.9.1 (CPU-only)

## Directory Structure
```
~/6g-openran-lite/
├── configs/config-lite.yaml  # Optimized configuration for 8GB RAM
├── scripts/setup-lite.sh     # Setup script
├── scripts/generate-report.py# Generate comprehensive report
├── tests/test-basic.py       # Basic functionality test
├── requirements-lite.txt     # Minimal dependencies
├── README.md                 # Documentation
├── docs/                     # Additional documentation
├── venv/                     # Python virtual environment
├── logs/                     # Log files
├── models/                   # Trained models storage
├── data/                     # Data storage
├── results/                  # Results storage
├── setup-report.txt          # Latest setup report
├── setup-report.json         # Latest setup report (JSON)
└── test-results-*.txt        # Test run results
```

## Quick Start Commands

### Activate Environment
```bash
cd ~/6g-openran-lite
source venv/bin/activate
source venv/bin/activate_lite  # Apply memory optimizations
```

### Run Tests
```bash
python3 tests/test-basic.py                    # Run basic tests
python3 tests/test-basic.py > results.txt      # Save results
```

### Generate Reports
```bash
python3 scripts/generate-report.py | tee report.txt
```

### Check Memory Usage
```bash
free -h                 # Simple memory check
htop                    # Interactive monitor
watch -n 1 free -h      # Real-time monitoring
```

## Installed Packages (Key)
- torch: 2.9.1
- numpy: 2.2.6
- scipy: 1.15.3
- pandas: 2.3.3
- matplotlib: 3.10.8
- scikit-learn: 1.7.2
- gym: 0.26.2
- gymnasium: 1.2.3
- pytest: 9.0.2

## Configuration Highlights (configs/config-lite.yaml)

### System Settings
- Mode: lightweight
- Max Memory: 6 GB (reserves 2GB for OS)
- CPU Cores: 4
- GPU: Disabled

### Enabled Models
- ✓ DQN (100 -> 64 -> 64 -> 50, 13,874 params)
- ✓ LSTM (32 hidden units, 2 layers)

### Disabled Models (Too Heavy)
- ✗ PPO Scheduler
- ✗ Transformer Beam Predictor

### Network Configuration
- Max UEs: 10 (reduced from 100)
- Resource Blocks: 25 (reduced from 100)
- Batch Size: 8-16 (reduced from 64)
- Training Episodes: 500 (reduced from 1000)

## Memory Optimization Settings
```bash
export OMP_NUM_THREADS=2
export MKL_NUM_THREADS=2
export OPENBLAS_NUM_THREADS=2
export PYTORCH_CUDA_ALLOC_CONF=max_split_size_mb:128
export USE_CPU_ONLY=1
```
*These are automatically set by activate_lite*

## Usage Tips

### Before Running Experiments
1. Close unnecessary applications (browser, IDE, etc.)
2. Check available memory: `free -h`
3. Activate environment with optimizations
4. Monitor memory during runs: `htop`

### Training Best Practices
- Train one model at a time
- Use batch_size=8 or 16
- Reduce sequence length if OOM
- Save checkpoints frequently
- Use early stopping

### If Out of Memory
1. Reduce batch size: `batch_size: 4`
2. Reduce hidden dimensions: `hidden_dim: 32`
3. Reduce users: `users: 3`
4. Disable monitoring: `monitoring.enabled: false`

## Test Results Summary
All 6/6 tests PASSED ✓

1. ✓ Dependencies Check
2. ✓ Memory Check (7.45 GB total, 3.24 GB available)
3. ✓ Configuration Load
4. ✓ RAN Simulation (5 users, 25 RBs, 74 Mbps throughput)
5. ✓ Core Network Simulation (5 UEs registered)
6. ✓ DQN Model Test (13,874 parameters)

## Next Steps

### Learning Path
1. Read README.md and documentation
2. Clone full repository:
   ```bash
   git clone https://github.com/harshitthakkarec22-gif/6g-openran.git
   ```
3. Study architecture documentation
4. Run simple examples
5. Modify config for experiments

### For Heavy Tasks
Use cloud resources:
- Google Colab (free GPU)
- Kaggle Notebooks (free GPU/TPU)  
- AWS Free Tier (EC2 t2.micro)
- GitHub Codespaces

## Troubleshooting

### ImportError for packages
```bash
source venv/bin/activate
pip install -r requirements-lite.txt
```

### Out of Memory
- Close other applications
- Reduce batch size in config
- Train smaller models
- Use swap space (slower)

### Slow Performance
- Check CPU throttling: `cpufreq-info`
- Ensure good cooling
- Reduce number of threads
- Close background processes

## Files Generated
- `setup-report.txt`: Comprehensive setup report
- `setup-report.json`: Machine-readable report
- `test-results-*.txt`: Timestamped test results
- `logs/`: Runtime logs (when running models)
- `models/checkpoints/`: Trained model checkpoints

## Support & Resources
- Full Repo: https://github.com/harshitthakkarec22-gif/6g-openran
- Documentation: See `docs/` in full repo
- Issues: GitHub Issues
- Status: **READY FOR USE** ✓

---
Generated: 2025-12-29
System: Intel i5-1035G1, 8GB RAM, Ubuntu/Linux
