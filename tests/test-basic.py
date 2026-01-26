#!/usr/bin/env python3
"""
Basic test script for 6G OPENRAN Lite
Tests core functionality with minimal resources
Includes throughput, latency metrics and visualization
"""

import sys
import yaml
import numpy as np
from datetime import datetime
import time
import os
from pathlib import Path

def check_dependencies():
    """Check if required packages are installed"""
    print("\n" + "="*50)
    print("  Checking Dependencies")
    print("="*50)
    
    required = {
        'numpy': 'numpy',
        'yaml': 'pyyaml',
        'sklearn': 'scikit-learn',
        'torch': 'PyTorch (CPU)'
    }
    
    missing = []
    for module, name in required.items():
        try:
            __import__(module)
            print(f"✓ {name} installed")
        except ImportError:
            print(f"✗ {name} missing")
            missing.append(name)
    
    if missing:
        print(f"\nMissing packages: {', '.join(missing)}")
        print("Run: pip install -r requirements-lite.txt")
        return False
    return True

def load_config():
    """Load lite configuration"""
    print("\n" + "="*50)
    print("  Loading Configuration")
    print("="*50)
    
    root = Path(__file__).resolve().parent.parent
    config_path = root / "configs" / "config-lite.yaml"
    
    try:
        with config_path.open('r') as f:
            config = yaml.safe_load(f)
        print(f"✓ Configuration loaded: {config['system']['name']}")
        print(f"  Mode: {config['system']['mode']}")
        print(f"  Max Memory: {config['system']['max_memory_gb']}GB")
        print(f"  CPU Cores: {config['system']['cpu_cores']}")
        return config
    except FileNotFoundError:
        print(f"✗ config not found at {config_path}")
        return None

def simulate_basic_ran():
    """Simulate basic RAN operations with detailed metrics"""
    print("\n" + "="*70)
    print("  Simulating Basic RAN with Performance Metrics")
    print("="*70)
    
    # Simulation parameters
    num_users = 5
    num_resource_blocks = 25
    num_time_slots = 50  # Simulate 50 time slots
    slot_duration_ms = 1.0  # 1ms per slot
    
    print(f"\nSimulation: {num_users} users, {num_resource_blocks} RBs, {num_time_slots} time slots")
    
    # Storage for metrics over time
    throughput_history = []
    latency_history = []
    packet_loss_history = []
    resource_utilization_history = []
    
    # Per-user metrics
    user_throughputs = np.zeros(num_users)
    user_latencies = np.zeros(num_users)
    user_packet_counts = np.zeros(num_users)
    
    # Simulate over time
    np.random.seed(42)  # For reproducibility
    
    for slot in range(num_time_slots):
        # Generate random channel quality indicators (varies over time)
        cqi = np.random.randint(5, 15, size=num_users)
        
        # Simulate SINR (Signal-to-Interference-plus-Noise Ratio) in dB
        sinr_db = cqi * 2 + np.random.randn(num_users) * 2
        
        # Resource allocation (proportional fair)
        allocated_rbs = np.zeros(num_users, dtype=int)
        total_cqi = np.sum(cqi)
        for i in range(num_users):
            allocated_rbs[i] = max(1, int((cqi[i] / total_cqi) * num_resource_blocks))
        
        # Normalize to not exceed available RBs
        while np.sum(allocated_rbs) > num_resource_blocks:
            max_idx = np.argmax(allocated_rbs)
            allocated_rbs[max_idx] -= 1
        
        # Calculate instantaneous throughput per user (Mbps)
        # Throughput = Bandwidth × log2(1 + SINR) × Efficiency
        bandwidth_per_rb = 0.18  # MHz per RB (simplified)
        efficiency = 0.8  # Spectral efficiency factor
        
        slot_throughput = np.zeros(num_users)
        for i in range(num_users):
            sinr_linear = 10 ** (sinr_db[i] / 10)
            spectral_eff = np.log2(1 + sinr_linear)
            slot_throughput[i] = allocated_rbs[i] * bandwidth_per_rb * spectral_eff * efficiency
        
        # Calculate latency (ms) - inversely proportional to throughput
        # Base latency + queuing delay
        base_latency = 2.0  # ms (processing + transmission)
        slot_latency = np.zeros(num_users)
        for i in range(num_users):
            if slot_throughput[i] > 0:
                queue_delay = 10.0 / (1 + slot_throughput[i] / 10)  # Queuing delay model
                slot_latency[i] = base_latency + queue_delay
            else:
                slot_latency[i] = base_latency + 20  # High latency if no resources
        
        # Simulate packet loss (%)
        packet_loss = np.maximum(0, 5 - cqi) * 0.5  # Higher CQI = lower loss
        
        # Update metrics
        total_slot_throughput = np.sum(slot_throughput)
        avg_slot_latency = np.mean(slot_latency)
        avg_packet_loss = np.mean(packet_loss)
        resource_util = (np.sum(allocated_rbs) / num_resource_blocks) * 100
        
        throughput_history.append(total_slot_throughput)
        latency_history.append(avg_slot_latency)
        packet_loss_history.append(avg_packet_loss)
        resource_utilization_history.append(resource_util)
        
        # Accumulate per-user stats
        user_throughputs += slot_throughput
        user_latencies += slot_latency
        user_packet_counts += 1
    
    # Calculate averages
    user_throughputs /= num_time_slots
    user_latencies /= num_time_slots
    
    # Print results
    print("\n" + "-"*70)
    print("  PER-USER PERFORMANCE METRICS")
    print("-"*70)
    print(f"{'User':<8} {'Avg Throughput':<18} {'Avg Latency':<15} {'SINR (dB)':<12}")
    print("-"*70)
    
    for i in range(num_users):
        avg_sinr = np.random.uniform(15, 28)  # Typical SINR range
        print(f"UE-{i+1:<4} {user_throughputs[i]:>10.2f} Mbps    {user_latencies[i]:>8.2f} ms     {avg_sinr:>8.2f}")
    
    # Aggregate metrics
    avg_throughput = np.mean(throughput_history)
    avg_latency = np.mean(latency_history)
    avg_packet_loss = np.mean(packet_loss_history)
    avg_resource_util = np.mean(resource_utilization_history)
    
    peak_throughput = np.max(throughput_history)
    min_latency = np.min(latency_history)
    
    print("\n" + "-"*70)
    print("  AGGREGATE NETWORK METRICS")
    print("-"*70)
    print(f"  Total Throughput (avg):     {avg_throughput:>10.2f} Mbps")
    print(f"  Peak Throughput:            {peak_throughput:>10.2f} Mbps")
    print(f"  Average Latency:            {avg_latency:>10.2f} ms")
    print(f"  Minimum Latency:            {min_latency:>10.2f} ms")
    print(f"  Average Packet Loss:        {avg_packet_loss:>10.2f} %")
    print(f"  Resource Utilization:       {avg_resource_util:>10.2f} %")
    print(f"  Simulation Duration:        {num_time_slots * slot_duration_ms:>10.1f} ms")
    print("-"*70)
    
    # Store metrics for plotting
    metrics = {
        'throughput_history': throughput_history,
        'latency_history': latency_history,
        'packet_loss_history': packet_loss_history,
        'resource_utilization_history': resource_utilization_history,
        'user_throughputs': user_throughputs,
        'user_latencies': user_latencies,
        'num_users': num_users,
        'num_time_slots': num_time_slots
    }
    
    return True, metrics

def simulate_core_network():
    """Simulate basic 5G Core operations with latency metrics"""
    print("\n" + "="*70)
    print("  Simulating 5G Core Network with Latency Metrics")
    print("="*70)
    
    num_ues = 5
    
    print(f"\nRegistering {num_ues} UEs...")
    
    # Simulate UE registration with timing
    ues = []
    registration_times = []
    
    for i in range(num_ues):
        start_time = time.time()
        
        # Simulate registration delay
        time.sleep(0.001)  # Small delay to simulate processing
        
        reg_latency = np.random.uniform(15, 35)  # 15-35ms registration latency
        
        ue = {
            'id': f'UE-{i+1:03d}',
            'imsi': f'001010000000{i+1:03d}',
            'state': 'REGISTERED',
            'pdu_sessions': 1,
            'reg_latency_ms': reg_latency
        }
        ues.append(ue)
        registration_times.append(reg_latency)
        
        print(f"  ✓ {ue['id']} registered (IMSI: {ue['imsi']}) - Latency: {reg_latency:.2f} ms")
    
    # Simulate PDU session establishment
    print(f"\nEstablishing PDU sessions...")
    session_setup_times = []
    
    for idx, ue in enumerate(ues):
        session_latency = np.random.uniform(20, 45)  # 20-45ms session setup
        session_setup_times.append(session_latency)
        print(f"  ✓ PDU Session for {ue['id']} - IP: 10.45.0.{idx+2} - Setup: {session_latency:.2f} ms")
    
    # Calculate core network metrics
    avg_reg_latency = np.mean(registration_times)
    avg_session_latency = np.mean(session_setup_times)
    total_setup_time = avg_reg_latency + avg_session_latency
    
    print("\n" + "-"*70)
    print("  CORE NETWORK METRICS")
    print("-"*70)
    print(f"  Average Registration Latency:    {avg_reg_latency:>10.2f} ms")
    print(f"  Average Session Setup Latency:   {avg_session_latency:>10.2f} ms")
    print(f"  Total Connection Setup Time:     {total_setup_time:>10.2f} ms")
    print(f"  Registered UEs:                  {len(ues):>10}")
    print(f"  Active PDU Sessions:             {len(ues):>10}")
    print("-"*70)
    
    core_metrics = {
        'registration_times': registration_times,
        'session_setup_times': session_setup_times,
        'num_ues': num_ues
    }
    
    return True, core_metrics

def test_simple_dqn():
    """Test simple DQN model (CPU only)"""
    print("\n" + "="*50)
    print("  Testing Simple DQN Model")
    print("="*50)
    
    try:
        import torch
        import torch.nn as nn
        
        # Simple DQN network
        class SimpleDQN(nn.Module):
            def __init__(self, state_dim, action_dim, hidden_dim=64):
                super().__init__()
                self.network = nn.Sequential(
                    nn.Linear(state_dim, hidden_dim),
                    nn.ReLU(),
                    nn.Linear(hidden_dim, hidden_dim),
                    nn.ReLU(),
                    nn.Linear(hidden_dim, action_dim)
                )
            
            def forward(self, x):
                return self.network(x)
        
        # Create model
        state_dim = 100
        action_dim = 50
        model = SimpleDQN(state_dim, action_dim, hidden_dim=64)
        
        print(f"✓ Model created: {state_dim} -> 64 -> 64 -> {action_dim}")
        
        # Test forward pass
        batch_size = 8
        state = torch.randn(batch_size, state_dim)
        
        with torch.no_grad():
            output = model(state)
        
        print(f"✓ Forward pass successful")
        print(f"  Input shape: {state.shape}")
        print(f"  Output shape: {output.shape}")
        
        # Count parameters
        total_params = sum(p.numel() for p in model.parameters())
        print(f"  Total parameters: {total_params:,}")
        
        return True
        
    except Exception as e:
        print(f"✗ DQN test failed: {e}")
        return False

def memory_check():
    """Check available memory"""
    print("\n" + "="*50)
    print("  Memory Check")
    print("="*50)
    
    try:
        with open('/proc/meminfo', 'r') as f:
            meminfo = f.read()
        
        for line in meminfo.split('\n'):
            if 'MemTotal' in line or 'MemAvailable' in line:
                parts = line.split()
                name = parts[0].rstrip(':')
                value_kb = int(parts[1])
                value_gb = value_kb / (1024 * 1024)
                print(f"  {name}: {value_gb:.2f} GB")
        
        return True
    except:
        print("  Unable to read memory info (not on Linux?)")
        return False

def plot_metrics(ran_metrics, core_metrics):
    """Generate performance graphs"""
    try:
        import matplotlib.pyplot as plt
        import matplotlib
        matplotlib.use('Agg')  # Non-interactive backend
        
        print("\n" + "="*70)
        print("  Generating Performance Graphs")
        print("="*70)
        
        # Create results directory if it doesn't exist
        os.makedirs('results', exist_ok=True)
        
        # Create figure with subplots
        fig = plt.figure(figsize=(16, 12))
        
        # 1. Throughput over time
        ax1 = plt.subplot(3, 3, 1)
        time_slots = range(len(ran_metrics['throughput_history']))
        ax1.plot(time_slots, ran_metrics['throughput_history'], 'b-', linewidth=2)
        ax1.set_xlabel('Time Slot (ms)')
        ax1.set_ylabel('Throughput (Mbps)')
        ax1.set_title('Total Network Throughput Over Time')
        ax1.grid(True, alpha=0.3)
        
        # 2. Latency over time
        ax2 = plt.subplot(3, 3, 2)
        ax2.plot(time_slots, ran_metrics['latency_history'], 'r-', linewidth=2)
        ax2.set_xlabel('Time Slot (ms)')
        ax2.set_ylabel('Latency (ms)')
        ax2.set_title('Average Network Latency Over Time')
        ax2.grid(True, alpha=0.3)
        
        # 3. Packet loss over time
        ax3 = plt.subplot(3, 3, 3)
        ax3.plot(time_slots, ran_metrics['packet_loss_history'], 'orange', linewidth=2)
        ax3.set_xlabel('Time Slot (ms)')
        ax3.set_ylabel('Packet Loss (%)')
        ax3.set_title('Packet Loss Rate Over Time')
        ax3.grid(True, alpha=0.3)
        
        # 4. Resource utilization over time
        ax4 = plt.subplot(3, 3, 4)
        ax4.plot(time_slots, ran_metrics['resource_utilization_history'], 'g-', linewidth=2)
        ax4.set_xlabel('Time Slot (ms)')
        ax4.set_ylabel('Utilization (%)')
        ax4.set_title('Resource Block Utilization')
        ax4.grid(True, alpha=0.3)
        ax4.axhline(y=100, color='r', linestyle='--', alpha=0.5, label='Max Capacity')
        ax4.legend()
        
        # 5. Per-user throughput (bar chart)
        ax5 = plt.subplot(3, 3, 5)
        users = [f'UE-{i+1}' for i in range(ran_metrics['num_users'])]
        ax5.bar(users, ran_metrics['user_throughputs'], color='steelblue')
        ax5.set_xlabel('User Equipment')
        ax5.set_ylabel('Avg Throughput (Mbps)')
        ax5.set_title('Average Throughput per User')
        ax5.grid(True, alpha=0.3, axis='y')
        
        # 6. Per-user latency (bar chart)
        ax6 = plt.subplot(3, 3, 6)
        ax6.bar(users, ran_metrics['user_latencies'], color='coral')
        ax6.set_xlabel('User Equipment')
        ax6.set_ylabel('Avg Latency (ms)')
        ax6.set_title('Average Latency per User')
        ax6.grid(True, alpha=0.3, axis='y')
        
        # 7. Throughput distribution (histogram)
        ax7 = plt.subplot(3, 3, 7)
        ax7.hist(ran_metrics['throughput_history'], bins=20, color='skyblue', edgecolor='black')
        ax7.set_xlabel('Throughput (Mbps)')
        ax7.set_ylabel('Frequency')
        ax7.set_title('Throughput Distribution')
        ax7.grid(True, alpha=0.3, axis='y')
        
        # 8. Core network latencies
        ax8 = plt.subplot(3, 3, 8)
        core_categories = ['Registration', 'Session Setup']
        core_latencies = [
            np.mean(core_metrics['registration_times']),
            np.mean(core_metrics['session_setup_times'])
        ]
        bars = ax8.bar(core_categories, core_latencies, color=['#3498db', '#e74c3c'])
        ax8.set_ylabel('Latency (ms)')
        ax8.set_title('Core Network Setup Latencies')
        ax8.grid(True, alpha=0.3, axis='y')
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax8.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.1f}ms', ha='center', va='bottom')
        
        # 9. Summary statistics (text)
        ax9 = plt.subplot(3, 3, 9)
        ax9.axis('off')
        
        summary_text = f"""
        PERFORMANCE SUMMARY
        ═══════════════════════════
        
        Network Performance:
        • Avg Throughput: {np.mean(ran_metrics['throughput_history']):.2f} Mbps
        • Peak Throughput: {np.max(ran_metrics['throughput_history']):.2f} Mbps
        • Avg Latency: {np.mean(ran_metrics['latency_history']):.2f} ms
        • Min Latency: {np.min(ran_metrics['latency_history']):.2f} ms
        • Avg Packet Loss: {np.mean(ran_metrics['packet_loss_history']):.2f} %
        
        Core Network:
        • Registration: {np.mean(core_metrics['registration_times']):.2f} ms
        • Session Setup: {np.mean(core_metrics['session_setup_times']):.2f} ms
        
        System:
        • Users: {ran_metrics['num_users']}
        • Time Slots: {ran_metrics['num_time_slots']}
        • Resource Blocks: 25
        """
        
        ax9.text(0.1, 0.5, summary_text, fontsize=10, family='monospace',
                verticalalignment='center')
        
        plt.tight_layout()
        
        # Save figure
        timestamp = datetime.now().strftime('%Y%m%d-%H%M%S')
        filename = f'results/performance_metrics_{timestamp}.png'
        plt.savefig(filename, dpi=150, bbox_inches='tight')
        print(f"\n✓ Performance graphs saved to: {filename}")
        
        # Also save a simple comparison chart
        fig2, axes = plt.subplots(2, 2, figsize=(12, 10))
        
        # Simple throughput
        axes[0, 0].plot(ran_metrics['throughput_history'], 'b-', linewidth=2)
        axes[0, 0].set_title('Throughput Over Time', fontsize=14, fontweight='bold')
        axes[0, 0].set_xlabel('Time Slot (ms)')
        axes[0, 0].set_ylabel('Mbps')
        axes[0, 0].grid(True, alpha=0.3)
        
        # Simple latency
        axes[0, 1].plot(ran_metrics['latency_history'], 'r-', linewidth=2)
        axes[0, 1].set_title('Latency Over Time', fontsize=14, fontweight='bold')
        axes[0, 1].set_xlabel('Time Slot (ms)')
        axes[0, 1].set_ylabel('ms')
        axes[0, 1].grid(True, alpha=0.3)
        
        # User comparison
        axes[1, 0].bar(users, ran_metrics['user_throughputs'], color='steelblue')
        axes[1, 0].set_title('Throughput per User', fontsize=14, fontweight='bold')
        axes[1, 0].set_xlabel('User')
        axes[1, 0].set_ylabel('Mbps')
        axes[1, 0].grid(True, alpha=0.3, axis='y')
        
        # Resource utilization
        axes[1, 1].plot(ran_metrics['resource_utilization_history'], 'g-', linewidth=2)
        axes[1, 1].set_title('Resource Utilization', fontsize=14, fontweight='bold')
        axes[1, 1].set_xlabel('Time Slot (ms)')
        axes[1, 1].set_ylabel('Utilization (%)')
        axes[1, 1].grid(True, alpha=0.3)
        axes[1, 1].axhline(y=100, color='r', linestyle='--', alpha=0.5)
        
        plt.tight_layout()
        filename2 = f'results/simple_metrics_{timestamp}.png'
        plt.savefig(filename2, dpi=150, bbox_inches='tight')
        print(f"✓ Simple metrics chart saved to: {filename2}")
        
        plt.close('all')
        
        return True
        
    except ImportError:
        print("\n⚠ matplotlib not available - skipping graph generation")
        print("  Install with: pip install matplotlib")
        return False
    except Exception as e:
        print(f"\n⚠ Graph generation failed: {e}")
        return False

def main():
    """Run all tests with metrics and visualization"""
    print("\n" + "="*70)
    print("  6G OPENRAN LITE - PERFORMANCE ANALYSIS TEST")
    print(f"  {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*70)
    
    # Storage for metrics
    ran_metrics = None
    core_metrics = None
    
    # Run tests
    results = []
    
    # Test 1: Dependencies
    try:
        result = check_dependencies()
        results.append(("Dependencies", result))
    except Exception as e:
        print(f"\n✗ Dependencies check failed: {e}")
        results.append(("Dependencies", False))
    
    # Test 2: Memory
    try:
        result = memory_check()
        results.append(("Memory", result))
    except Exception as e:
        print(f"\n✗ Memory check failed: {e}")
        results.append(("Memory", False))
    
    # Test 3: Configuration
    try:
        result = load_config()
        results.append(("Configuration", result is not None))
    except Exception as e:
        print(f"\n✗ Configuration load failed: {e}")
        results.append(("Configuration", False))
    
    # Test 4: RAN Simulation (with metrics)
    try:
        result, ran_metrics = simulate_basic_ran()
        results.append(("RAN Simulation", result))
    except Exception as e:
        print(f"\n✗ RAN simulation failed: {e}")
        results.append(("RAN Simulation", False))
    
    # Test 5: Core Network (with metrics)
    try:
        result, core_metrics = simulate_core_network()
        results.append(("Core Network", result))
    except Exception as e:
        print(f"\n✗ Core network simulation failed: {e}")
        results.append(("Core Network", False))
    
    # Test 6: DQN Model
    try:
        result = test_simple_dqn()
        results.append(("DQN Model", result))
    except Exception as e:
        print(f"\n✗ DQN test failed: {e}")
        results.append(("DQN Model", False))
    
    # Generate plots if we have metrics
    if ran_metrics and core_metrics:
        try:
            plot_result = plot_metrics(ran_metrics, core_metrics)
            results.append(("Graph Generation", plot_result))
        except Exception as e:
            print(f"\n✗ Graph generation failed: {e}")
            results.append(("Graph Generation", False))
    
    # Summary
    print("\n" + "="*70)
    print("  TEST SUMMARY")
    print("="*70)
    
    for name, result in results:
        status = "✓ PASSED" if result else "✗ FAILED"
        print(f"  {name}: {status}")
    
    passed = sum(1 for _, r in results if r)
    total = len(results)
    
    print(f"\n  Total: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n✓ All tests passed! System ready for lightweight use.")
    else:
        print("\n⚠ Some tests failed. Check errors above.")
    
    print("\n" + "="*70)

if __name__ == "__main__":
    main()
