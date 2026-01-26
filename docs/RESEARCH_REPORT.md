# 6G OPENRAN Lite: Research Report

## 1. Introduction
This report documents the 6G OPENRAN Lite simulation platform, a lightweight testbed for experimenting with 5G/6G-inspired RAN/Core architectures and AI/ML-driven resource management on constrained hardware (8 GB RAM). The platform simulates key network components (Core, RAN split, RIC concepts) and implements real ML models (DQN, LSTM) to study throughput, latency, and resource utilization under small-scale scenarios.

## 2. Background and Related Work
- 5G Core and RAN architecture: 3GPP TS 23.501 (System Architecture) and TS 38.401 (NG-RAN; CU/DU/RU functional split).
- Open RAN control: O-RAN Alliance Architecture Description (E2, A1, O1 interfaces), Near-RT and Non-RT RIC concepts.
- Network slicing: 3GPP TS 28.530/28.531 and service types (eMBB, URLLC, mMTC).
- 6G vision: ITU IMT-2030 framework; research white papers on AI-native RAN and sub-ms control loops.
- AI for RAN optimization: literature on RL-based resource allocation (e.g., DQN for scheduling) and sequence models (LSTM) for traffic prediction.

## 3. Gaps Addressed by This Project
- Absence of a lightweight, CPU-only testbed to prototype AI-driven RAN/Core control on modest hardware.
- Need for an educational simulator that exposes RIC concepts (Near-RT/Non-RT) without full O-RAN interface complexity.
- Rapid experimentation loop for RL-based schedulers and traffic prediction without vendor-proprietary stacks.
- Integrated metrics and visualization pipeline for throughput, latency, packet loss, and resource utilization.

## 4. Methodology

### 4.1 Configuration
- File: `configs/config-lite.yaml`
- Core: AMF, SMF, UPF enabled; UDM/AUSF/PCF disabled in lite mode.
- RAN: CU/DU enabled; RU disabled (simulation only); 25 resource blocks; 5 users.
- RIC: Near-RT RIC enabled (20 ms control loop, 2 xApps limit); Non-RT RIC disabled.
- Models: DQN (state_dim=100, action_dim=50, hidden=64), LSTM (input_dim=9, hidden=32, 2 layers); PPO/Transformer disabled.
- Training: 500 episodes cap; no parallel workers; TensorBoard off.

### 4.2 Simulation and Tests
- Script: `test-basic.py` (enhanced).
- Steps: dependency check → memory check → config load → RAN simulation (time-series over 50 slots) → Core simulation (registration and session setup latencies) → DQN forward-pass test → graph generation.
- Metrics collected per time slot and per user: throughput, latency, packet loss, resource utilization; SINR/CQI modeled stochastically.
- Visualization: matplotlib non-interactive backend; outputs saved to `results/`.

### 4.3 Data and Runs
- Environment: Python 3.10.12, CPU-only PyTorch 2.9.1.
- Representative run timestamp: 2025-12-29 18:17 UTC.

## 5. Results

### 5.1 Aggregate Network Metrics (sample run)
- Average total throughput: 22.77 Mbps
- Peak throughput: 27.66 Mbps
- Average latency: 9.07 ms
- Minimum latency: 8.50 ms
- Average packet loss: 0.00 %
- Resource utilization: 89.84 %
- Simulation duration: 50 ms (50 slots × 1 ms)

### 5.2 Per-User Metrics (sample run, 5 UEs)
- Average throughput per UE: 4.04–4.89 Mbps
- Average latency per UE: 8.93–9.33 ms
- SINR samples: ~17–27 dB (synthetic)

### 5.3 Core Network Metrics (sample run)
- Average registration latency: 29.22 ms
- Average PDU session setup latency: 31.23 ms
- Total connection setup time: 60.45 ms
- Registered UEs / active PDU sessions: 5 / 5

### 5.4 Visualizations
Generated to `results/`:
- `performance_metrics_20251229-181756.png` (9-panel dashboard: throughput, latency, packet loss, RB utilization, per-user bars, distribution, core latencies, summary)
- `simple_metrics_20251229-181756.png` (4-panel concise view)

### 5.5 Artifacts
- Logs/outputs: console run of `python3 tests/test-basic.py`
- Documentation: `METRICS_GUIDE.md`, `ENHANCEMENT_SUMMARY.txt`, `ARCHITECTURE_CLARIFICATION.md`, `QUICK_START_METRICS.md`

## 6. Discussion

### 6.1 Interpretation
- For a 5-user, 25-RB scenario, the simulator meets sub-10 ms average latency and ~4–5 Mbps per-UE throughput, aligning with small-cell eMBB targets in constrained environments.
- Zero packet loss in the sampled run reflects the simplified channel and traffic model; more realistic loss appears if CQI ranges are widened or traffic load increased.
- Resource utilization near 90% indicates the proportional-fair allocation remains efficient under current slot and RB settings.

### 6.2 Limitations
- No real O-RAN interfaces (E2, A1, O1) or 3GPP signaling stacks; protocol behavior is simulated.
- RU and RF are not modeled; channel is stochastic, not driven by a physical layer.
- AI/ML models are inference-only in the test; training loops are not exercised in this script.
- Results are small-scale; scaling to higher users/RBs or GPU acceleration is out of scope for lite mode.

### 6.3 Future Work
- Integrate configurable traffic models and mobility to stress latency and loss.
- Add E2/A1 message stubs to approximate RIC control flows.
- Exercise PPO/Transformer variants for scheduling and beam prediction.
- Export metrics to CSV/Parquet for statistical analysis; add regression tests over multiple seeds.
- Calibrate channel/SINR models against reference datasets or link-level simulators.

## 7. Conclusion
6G OPENRAN Lite provides a CPU-only, small-scale platform to explore 5G/6G-inspired architectures and AI-driven RAN/Core optimization. While it does not implement production 5G/O-RAN protocols, it offers a practical environment to prototype and compare resource allocation and traffic prediction strategies with built-in metrics and visualization. The provided scripts and documentation enable rapid experimentation and transparent reporting of throughput, latency, loss, and utilization outcomes.

## 8. References (indicative, for further reading)
- 3GPP TS 23.501: System Architecture for the 5G System.
- 3GPP TS 38.401: NG-RAN; Architecture description (CU/DU/RU split).
- O-RAN Alliance Architecture Description (latest release).
- ITU IMT-2030 (6G) Framework and overall objectives of the future development of IMT for 2030 and beyond.
- Research on RL for RAN scheduling (DQN-based resource allocation) and sequence models for traffic prediction (LSTM); survey articles on AI/ML in RAN optimization.
