# 6G OPENRAN Lite - 8GB RAM Setup

Lightweight version of 6G OPENRAN optimized for systems with **i5 CPU and 8GB RAM**.

## Quick Start

### 1. Setup Environment

```bash
# Make setup script executable
chmod +x scripts/setup-lite.sh

# Run setup
./scripts/setup-lite.sh

# Activate environment
source venv/bin/activate
source venv/bin/activate_lite
```

### 2. Run Basic Test

```bash
# Test the setup
python3 tests/test-basic.py
```

### 3. Clone Full Repository (Optional)

```bash
# Clone the full 6G OPENRAN repo
git clone https://github.com/harshitthakkarec22-gif/6g-openran.git
cd 6g-openran

# Use the lite config
cp ../configs/config-lite.yaml ./configs/
```

## What's Included

### ✅ Enabled Features (Lite Mode)

- **Core Network**: AMF, SMF, UPF (5-10 UEs)
- **RAN**: CU, DU (25 resource blocks)
- **Near-RT RIC**: Lightweight control loop (20ms)
- **AI/ML Models**:
  - DQN Resource Allocator (reduced parameters)
  - LSTM Traffic Predictor (reduced parameters)
- **Network Slicing**: eMBB, URLLC only
- **Basic Monitoring**: Logs and simple metrics

### ⚠️ Disabled Features (Too Heavy)

- Non-RT RIC
- PPO Scheduler
- Transformer Beam Predictor
- Advanced xApps
- TensorBoard monitoring
- Multiple parallel workers
- Full GPU acceleration

## Memory Optimization

The setup automatically configures:

```bash
# Thread limits
OMP_NUM_THREADS=2
MKL_NUM_THREADS=2

# PyTorch memory
PYTORCH_CUDA_ALLOC_CONF=max_split_size_mb:128

# CPU-only mode
USE_CPU_ONLY=1
```

## Configuration Differences

| Parameter | Full Version | Lite Version |
|-----------|--------------|--------------|
| Max UEs | 100 | 10 |
| Resource Blocks | 100 | 25 |
| DQN Hidden Dim | 256 | 64 |
| DQN Memory Size | 100000 | 5000 |
| Batch Size | 64 | 8-16 |
| LSTM Hidden Dim | 128 | 32 |
| Training Episodes | 1000 | 500 |
| Workers | 4-8 | 0 (single) |

## Usage Tips

### 1. Monitor Memory Usage

```bash
# Real-time monitoring
htop

# Or simple check
free -h
watch -n 1 free -h
```

### 2. Train Models Individually

```bash
# Train only DQN (not all at once)
python3 train_dqn.py --config config-lite.yaml

# Then train LSTM separately
python3 train_lstm.py --config config-lite.yaml
```

### 3. Use Cloud for Heavy Tasks

For full model training, use:
- **Google Colab**: Free GPU for notebooks
- **Kaggle Notebooks**: Free GPU/TPU
- **AWS Free Tier**: EC2 t2.micro
- **GitHub Codespaces**: Free tier available

### 4. Close Other Applications

Before running simulations:
```bash
# Close browser, IDE, etc.
# Keep only terminal open
```

## Troubleshooting

### Out of Memory Error

```bash
# Reduce batch size in config-lite.yaml
batch_size: 8  # or even 4

# Reduce number of users
users: 3  # instead of 5
```

### Slow Performance

```bash
# Reduce simulation duration
simulation:
  duration_s: 30  # instead of 60

# Disable monitoring
monitoring:
  enabled: false
```

### Import Errors

```bash
# Reinstall dependencies
source venv/bin/activate
pip install -r requirements-lite.txt
```

## System Requirements

**Minimum:**
- CPU: Intel i5 (4 cores)
- RAM: 8GB
- Storage: 20GB free
- OS: Ubuntu 20.04+ or similar Linux

**Recommended for Better Performance:**
- Close all other applications
- Use SSD (not HDD)
- Ensure good cooling (prevent thermal throttling)

## What Can You Learn?

Even with limited resources, you can:

1. **Understand Architecture**: Study RAN, Core, RIC components
2. **Test Small Simulations**: 5-10 users, basic scenarios
3. **Develop Code**: Write and test individual modules
4. **Run Basic AI Models**: Small-scale DQN and LSTM
5. **Learn Concepts**: Network slicing, O-RAN interfaces
6. **Prototype Features**: Test new ideas before scaling

## Scaling Up Later

When you get access to better hardware:

1. Increase parameters in config
2. Enable disabled features
3. Add GPU support
4. Run full training
5. Deploy all components simultaneously

## Performance Expectations

### What Works Well ✅
- Learning and studying code
- Small simulations (5-10 users)
- Individual component testing
- Basic AI model training
- Configuration experiments

### What May Struggle ⚠️
- Large-scale simulations (100+ users)
- Full stack deployment
- Multiple AI models training simultaneously
- Real-time monitoring dashboards
- Heavy data processing

## Next Steps

1. Run `test-basic.py` to verify setup
2. Study the architecture documentation
3. Start with simple examples
4. Gradually increase complexity
5. Use cloud resources for heavy tasks

## Support

For issues specific to 8GB setup:
1. Check configuration is using lite settings
2. Monitor memory with `htop`
3. Reduce batch sizes if needed
4. Use cloud for training if stuck

## License

Same as parent project (MIT License)
