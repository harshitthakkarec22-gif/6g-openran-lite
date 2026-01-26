# 6G OPENRAN Lite - Performance Metrics Guide

## Overview
The enhanced test script (`tests/test-basic.py`) now includes comprehensive performance metrics and visualization capabilities for measuring network performance parameters.

## Measured Parameters

### 📊 RAN (Radio Access Network) Metrics

#### Throughput
- **Per-User Throughput**: Average data rate achieved by each UE (Mbps)
- **Total Network Throughput**: Aggregate throughput across all users
- **Peak Throughput**: Maximum throughput achieved during simulation
- **Formula**: `Throughput = RBs × Bandwidth × log₂(1 + SINR) × Efficiency`

#### Latency
- **Per-User Latency**: Average end-to-end delay for each UE (milliseconds)
- **Average Network Latency**: Mean latency across all users
- **Minimum Latency**: Best-case latency observed
- **Components**: Base latency (2ms) + Queuing delay (traffic-dependent)

#### Other RAN Metrics
- **SINR (Signal-to-Interference-plus-Noise Ratio)**: Channel quality in dB
- **Packet Loss Rate**: Percentage of packets lost due to poor channel conditions
- **Resource Utilization**: Percentage of allocated resource blocks (out of 25 RBs)
- **Channel Quality Indicator (CQI)**: 5-15 scale indicating channel conditions

### 🌐 Core Network Metrics

#### Connection Setup Latency
- **Registration Latency**: Time to register UE with AMF (15-35ms range)
- **Session Setup Latency**: Time to establish PDU session (20-45ms range)
- **Total Connection Time**: Combined registration + session setup time

#### Network Statistics
- **Registered UEs**: Number of successfully registered user equipment
- **Active PDU Sessions**: Number of established data sessions
- **IP Assignment**: Successful IP address allocation

### 🤖 AI/ML Model Metrics

#### DQN (Deep Q-Network) Model
- **Architecture**: 100 → 64 → 64 → 50 (input → hidden layers → output)
- **Total Parameters**: 13,874 trainable parameters
- **Device**: CPU-only operation
- **Memory Footprint**: Optimized for 8GB RAM systems

## Running the Enhanced Test

### Basic Execution
```bash
cd ~/6g-openran-lite
source venv/bin/activate
source venv/bin/activate_lite  # Apply memory optimizations
python3 tests/test-basic.py
```

### Save Output to File
```bash
python3 tests/test-basic.py | tee results/test-output-$(date +%Y%m%d-%H%M%S).txt
```

### Run Multiple Times for Statistics
```bash
for i in {1..5}; do
    echo "Run $i:"
    python3 tests/test-basic.py >> results/multi-run-results.txt
    echo "---" >> results/multi-run-results.txt
done
```

## Understanding the Output

### Console Output Structure

1. **Dependencies Check**: Validates installed packages
2. **Memory Check**: Shows available system memory
3. **Configuration Load**: Loads lite configuration parameters
4. **RAN Simulation**: 
   - Per-user performance table
   - Aggregate network metrics
5. **Core Network Simulation**:
   - UE registration events
   - PDU session establishment
   - Core network latency metrics
6. **DQN Model Test**: Neural network validation
7. **Graph Generation**: Creates visualization files

### Sample Output Interpretation

```
PER-USER PERFORMANCE METRICS
----------------------------------------------------------------------
User     Avg Throughput     Avg Latency     SINR (dB)   
----------------------------------------------------------------------
UE-1          4.85 Mbps        8.94 ms        23.90
```

**Interpretation**:
- **UE-1** achieved an average throughput of **4.85 Mbps**
- Average latency was **8.94 ms** (excellent for 5G)
- SINR of **23.90 dB** indicates good signal quality

```
AGGREGATE NETWORK METRICS
----------------------------------------------------------------------
  Total Throughput (avg):          22.77 Mbps
  Peak Throughput:                 27.66 Mbps
  Average Latency:                  9.07 ms
```

**Interpretation**:
- Network supports **22.77 Mbps** on average across 5 users
- Can peak at **27.66 Mbps** under optimal conditions
- **9.07 ms** latency meets 5G requirements (<10ms for eMBB)

## Generated Graphs

### Performance Metrics Dashboard
**File**: `results/performance_metrics_TIMESTAMP.png`

Contains 9 subplots:
1. **Total Network Throughput Over Time**: Line graph showing throughput variations
2. **Average Network Latency Over Time**: Latency trends across time slots
3. **Packet Loss Rate Over Time**: Packet loss percentage variations
4. **Resource Block Utilization**: Shows RB allocation efficiency
5. **Average Throughput per User**: Bar chart comparing user performance
6. **Average Latency per User**: Bar chart showing per-user delays
7. **Throughput Distribution**: Histogram of throughput values
8. **Core Network Setup Latencies**: Registration vs Session setup times
9. **Performance Summary**: Text-based statistics summary

### Simple Metrics Chart
**File**: `results/simple_metrics_TIMESTAMP.png`

Contains 4 key plots:
1. **Throughput Over Time**: Clean line plot of network throughput
2. **Latency Over Time**: Clean line plot of network latency
3. **Throughput per User**: Bar comparison of user performance
4. **Resource Utilization**: Utilization percentage over time

## Interpreting the Graphs

### Throughput Graph
- **Good**: Consistent line with small variations (±2 Mbps)
- **Bad**: Large spikes or frequent drops to zero
- **Target**: Average >20 Mbps for 5 users (4 Mbps per user)

### Latency Graph
- **Excellent**: <5ms consistently
- **Good**: 5-10ms range
- **Acceptable**: 10-20ms
- **Poor**: >20ms or high variation
- **Target for eMBB**: <10ms
- **Target for URLLC**: <1ms

### Resource Utilization
- **Efficient**: 80-95% utilization
- **Under-utilized**: <60% (wasted resources)
- **Congested**: 100% sustained (need more RBs)
- **Target**: 85-90% for optimal efficiency

### Packet Loss
- **Excellent**: 0% packet loss
- **Good**: <1% packet loss
- **Acceptable**: 1-3% packet loss
- **Poor**: >3% packet loss

## Customizing the Simulation

### Modify Configuration Parameters

Edit `configs/config-lite.yaml`:

```yaml
simulation:
  duration_s: 60      # Increase simulation time
  users: 10           # More users (if memory allows)
  
ran:
  du:
    resource_blocks: 25  # Increase RBs (max 50 for lite)
```

### Adjust Test Script Parameters

Edit `tests/test-basic.py` line 67-70:

```python
num_users = 5           # Change user count
num_resource_blocks = 25  # Change RB count
num_time_slots = 50    # Increase time slots for longer simulation
slot_duration_ms = 1.0  # Change time resolution
```

## Performance Benchmarks

### Expected Values (Lite Setup)

| Parameter | Good | Excellent | Target |
|-----------|------|-----------|---------|
| Per-User Throughput | 3-5 Mbps | >5 Mbps | 4 Mbps |
| Total Throughput | 20-25 Mbps | >25 Mbps | 22 Mbps |
| Latency | 8-10 ms | <8 ms | <10 ms |
| Packet Loss | <1% | 0% | 0% |
| Resource Util | 80-90% | 85-95% | 90% |
| Registration | 20-35 ms | <25 ms | 30 ms |
| Session Setup | 25-45 ms | <30 ms | 35 ms |

### 5G Performance Requirements

| Slice Type | Throughput | Latency | Reliability |
|------------|-----------|---------|-------------|
| eMBB | 1 Gbps | <10 ms | 99.9% |
| URLLC | 10 Mbps | <1 ms | 99.999% |
| mMTC | 10 kbps | <10 s | 99% |

*Note: Lite version achieves scaled-down versions of these targets*

## Research Applications

### 1. Resource Allocation Studies
- Modify allocation algorithms in `simulate_basic_ran()`
- Compare throughput/fairness trade-offs
- Test different scheduling policies

### 2. QoS Analysis
- Vary user demands and priorities
- Measure impact on latency/throughput
- Evaluate slice isolation

### 3. Channel Model Experiments
- Change CQI distribution patterns
- Simulate different mobility scenarios
- Test handover performance

### 4. Load Testing
- Increase number of users gradually
- Find system capacity limits
- Analyze degradation patterns

### 5. ML Model Comparison
- Compare DQN vs other algorithms
- Measure convergence rates
- Analyze resource efficiency

## Troubleshooting

### Issue: Graphs Not Generated
```bash
# Install matplotlib if missing
pip install matplotlib

# Check for errors
python3 tests/test-basic.py 2>&1 | grep -i error
```

### Issue: Memory Errors
```python
# In tests/test-basic.py, reduce:
num_users = 3           # Reduce from 5
num_time_slots = 30     # Reduce from 50
```

### Issue: Poor Performance Metrics
- Close other applications
- Check CPU throttling: `cpufreq-info`
- Monitor during run: `htop`
- Ensure cooling is adequate

## Advanced Usage

### Batch Testing Different Configurations
```bash
#!/bin/bash
# test-variations.sh

for users in 3 5 7 10; do
    for rbs in 15 25 35; do
        echo "Testing: $users users, $rbs RBs"
        # Modify config and run test
        sed -i "s/users: .*/users: $users/" configs/config-lite.yaml
        python3 tests/test-basic.py > results/test_u${users}_rb${rbs}.txt
    done
done
```

### Compare Results Over Time
```bash
# Track performance trends
python3 tests/test-basic.py | grep "Total Throughput" >> throughput_log.txt
python3 tests/test-basic.py | grep "Average Latency" >> latency_log.txt
```

### Export Metrics to CSV
Add to `tests/test-basic.py`:
```python
import csv

def save_metrics_csv(metrics, filename):
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Time', 'Throughput', 'Latency', 'Loss'])
        for i, (t, l, p) in enumerate(zip(
            metrics['throughput_history'],
            metrics['latency_history'],
            metrics['packet_loss_history'])):
            writer.writerow([i, t, l, p])
```

## Results Directory Structure

```
results/
├── performance_metrics_20251229-181756.png  # Comprehensive dashboard
├── simple_metrics_20251229-181756.png       # Simple 4-panel view
├── test-output-20251229-181756.txt          # Console output
└── metrics_data.csv                         # Raw data (if exported)
```

## Integration with Full Repository

To use these metrics with the full 6G OPENRAN repository:

1. Clone full repo:
   ```bash
   git clone https://github.com/harshitthakkarec22-gif/6g-openran.git
   ```

2. Copy test script:
   ```bash
   cp ~/6g-openran-lite/tests/test-basic.py 6g-openran/tests/
   ```

3. Adapt for full system:
   - Increase parameters in script
   - Enable all components
   - Use full configuration

## Citation & References

If using these metrics for research publications:

```
@software{6g_openran_lite,
  title = {6G OPENRAN Lite - Performance Metrics},
  author = {Your Name},
  year = {2025},
  url = {https://github.com/harshitthakkarec22-gif/6g-openran}
}
```

## Support & Feedback

- Issues: GitHub Issues page
- Discussions: GitHub Discussions
- Full Documentation: See `docs/` in main repository

---

**Last Updated**: 2025-12-29  
**Version**: 1.0  
**Status**: Production Ready ✓
