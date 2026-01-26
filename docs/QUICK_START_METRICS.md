# 🚀 Quick Start - Performance Metrics

## Run Test with Metrics & Graphs

```bash
cd ~/6g-openran-lite
source venv/bin/activate
source venv/bin/activate_lite
python3 tests/test-basic.py
```

## View Generated Graphs

```bash
# Open comprehensive dashboard
xdg-open results/performance_metrics_*.png

# Open simple metrics view
xdg-open results/simple_metrics_*.png
```

## Key Metrics You'll See

| Metric | Expected Value | What It Means |
|--------|---------------|---------------|
| **Throughput** | 20-25 Mbps | Total data rate across 5 users |
| **Latency** | 8-10 ms | End-to-end delay (excellent for 5G) |
| **Packet Loss** | 0-1% | Reliability of data transmission |
| **Resource Utilization** | 85-90% | How efficiently RBs are used |

## Sample Output

```
PER-USER PERFORMANCE METRICS
----------------------------------------------------------------------
User     Avg Throughput     Avg Latency     SINR (dB)   
----------------------------------------------------------------------
UE-1          4.85 Mbps        8.94 ms        23.90
UE-2          4.04 Mbps        9.33 ms        17.11
UE-3          4.78 Mbps        8.94 ms        26.84
UE-4          4.89 Mbps        8.93 ms        25.69
UE-5          4.20 Mbps        9.20 ms        27.35

AGGREGATE NETWORK METRICS
----------------------------------------------------------------------
  Total Throughput (avg):          22.77 Mbps ✓
  Peak Throughput:                 27.66 Mbps
  Average Latency:                  9.07 ms ✓
  Minimum Latency:                  8.50 ms
  Average Packet Loss:              0.00 % ✓
  Resource Utilization:            89.84 % ✓
```

## Generated Graphs Include

1. **Throughput Over Time** - Line graph showing network capacity
2. **Latency Over Time** - Response time variations
3. **Per-User Performance** - Bar charts comparing users
4. **Resource Utilization** - Efficiency tracking
5. **Packet Loss Rate** - Reliability metrics
6. **Core Network Latencies** - Setup time breakdowns

## Customize Simulation

Edit `tests/test-basic.py` lines 67-70:

```python
num_users = 5           # Change to 3, 7, or 10
num_resource_blocks = 25  # Change to 15, 35, or 50
num_time_slots = 50     # Increase for longer simulation
```

## Full Documentation

- **METRICS_GUIDE.md** - Complete guide (363 lines)
- **ENHANCEMENT_SUMMARY.txt** - What was added (267 lines)
- **README.md** - Project overview
- **QUICK_REFERENCE.md** - Command reference

## For Research

This test enables:
- ✅ Resource allocation studies
- ✅ QoS analysis
- ✅ Channel modeling experiments
- ✅ ML algorithm benchmarking
- ✅ Network capacity planning

## Next Steps

1. Run test and review metrics
2. Open generated graphs
3. Read METRICS_GUIDE.md for details
4. Customize parameters for your research
5. Scale up with full repository when ready

---

**Status**: Ready to use ✓  
**Test Pass Rate**: 7/7 (100%)  
**Last Updated**: 2025-12-29
