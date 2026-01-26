#!/usr/bin/env python3
"""
Generate comprehensive setup report for 6G OPENRAN Lite
"""

import sys
import yaml
import json
import subprocess
from datetime import datetime
import platform
from pathlib import Path

def get_system_info():
    """Get system information"""
    info = {
        'hostname': platform.node(),
        'os': platform.system(),
        'os_release': platform.release(),
        'architecture': platform.machine(),
        'processor': platform.processor(),
        'python_version': platform.python_version(),
        'timestamp': datetime.now().isoformat()
    }
    
    # CPU info
    try:
        with open('/proc/cpuinfo', 'r') as f:
            cpuinfo = f.read()
            for line in cpuinfo.split('\n'):
                if 'model name' in line:
                    info['cpu_model'] = line.split(':')[1].strip()
                    break
    except:
        info['cpu_model'] = 'Unknown'
    
    # Memory info
    try:
        with open('/proc/meminfo', 'r') as f:
            meminfo = f.read()
            for line in meminfo.split('\n'):
                if 'MemTotal' in line:
                    kb = int(line.split()[1])
                    info['memory_total_gb'] = round(kb / (1024**2), 2)
                elif 'MemAvailable' in line:
                    kb = int(line.split()[1])
                    info['memory_available_gb'] = round(kb / (1024**2), 2)
    except:
        pass
    
    return info

def get_package_versions():
    """Get installed package versions"""
    packages = {}
    try:
        result = subprocess.run(['pip', 'list'], capture_output=True, text=True)
        for line in result.stdout.split('\n')[2:]:  # Skip header
            if line.strip():
                parts = line.split()
                if len(parts) >= 2:
                    packages[parts[0]] = parts[1]
    except:
        pass
    
    return packages

def load_config():
    """Load configuration"""
    root = Path(__file__).resolve().parent.parent
    config_path = root / "configs" / "config-lite.yaml"
    try:
        with config_path.open('r') as f:
            return yaml.safe_load(f)
    except:
        return {}

def run_test():
    """Run basic test and capture output"""
    root = Path(__file__).resolve().parent.parent
    test_path = root / "tests" / "test-basic.py"
    try:
        result = subprocess.run(['python3', str(test_path)], 
                              capture_output=True, text=True, timeout=60)
        return {
            'stdout': result.stdout,
            'stderr': result.stderr,
            'returncode': result.returncode,
            'success': result.returncode == 0
        }
    except Exception as e:
        return {
            'error': str(e),
            'success': False
        }

def generate_report():
    """Generate comprehensive report"""
    print("="*70)
    print("  6G OPENRAN LITE - SETUP REPORT")
    print(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*70)
    
    # System Information
    print("\n" + "="*70)
    print("  SYSTEM INFORMATION")
    print("="*70)
    sysinfo = get_system_info()
    for key, value in sysinfo.items():
        print(f"  {key.replace('_', ' ').title()}: {value}")
    
    # Configuration
    print("\n" + "="*70)
    print("  CONFIGURATION")
    print("="*70)
    config = load_config()
    if config:
        print(f"  System Name: {config.get('system', {}).get('name', 'N/A')}")
        print(f"  Mode: {config.get('system', {}).get('mode', 'N/A')}")
        print(f"  Max Memory: {config.get('system', {}).get('max_memory_gb', 'N/A')} GB")
        print(f"  CPU Cores: {config.get('system', {}).get('cpu_cores', 'N/A')}")
        print(f"  GPU Enabled: {config.get('system', {}).get('use_gpu', False)}")
        
        # Enabled models
        models = config.get('models', {})
        print("\n  Enabled Models:")
        for model_name, model_config in models.items():
            if isinstance(model_config, dict) and model_config.get('enabled'):
                print(f"    ✓ {model_name.upper()}")
    
    # Key Package Versions
    print("\n" + "="*70)
    print("  KEY PACKAGE VERSIONS")
    print("="*70)
    packages = get_package_versions()
    key_packages = ['torch', 'numpy', 'scipy', 'pandas', 'matplotlib', 
                    'scikit-learn', 'gym', 'gymnasium', 'pytest', 'pyyaml']
    for pkg in key_packages:
        version = packages.get(pkg, 'Not installed')
        print(f"  {pkg:20s}: {version}")
    
    # Test Results
    print("\n" + "="*70)
    print("  TEST RESULTS")
    print("="*70)
    print("\nRunning tests...")
    test_result = run_test()
    
    if test_result.get('success'):
        print("✓ All tests PASSED\n")
        print(test_result['stdout'])
    else:
        print("✗ Tests FAILED\n")
        if 'error' in test_result:
            print(f"Error: {test_result['error']}")
        else:
            print(test_result.get('stdout', ''))
            if test_result.get('stderr'):
                print("\nErrors:")
                print(test_result['stderr'])
    
    # File Structure
    print("\n" + "="*70)
    print("  FILE STRUCTURE")
    print("="*70)
    try:
        result = subprocess.run(['ls', '-lh'], capture_output=True, text=True)
        print(result.stdout)
    except:
        print("  Could not list files")
    
    # Summary
    print("\n" + "="*70)
    print("  SUMMARY")
    print("="*70)
    print(f"  Setup Date: {datetime.now().strftime('%Y-%m-%d')}")
    print(f"  System: {sysinfo.get('cpu_model', 'Unknown')}")
    print(f"  RAM: {sysinfo.get('memory_total_gb', 'Unknown')} GB")
    print(f"  Python: {sysinfo.get('python_version', 'Unknown')}")
    print(f"  PyTorch: {packages.get('torch', 'Not installed')}")
    print(f"  Tests Passed: {'YES' if test_result.get('success') else 'NO'}")
    print(f"  Status: {'READY FOR USE' if test_result.get('success') else 'NEEDS ATTENTION'}")
    print("="*70)
    
    # Save JSON report
    json_report = {
        'generated': datetime.now().isoformat(),
        'system': sysinfo,
        'config': config,
        'packages': {k: v for k, v in packages.items() if k in key_packages},
        'test_result': {
            'success': test_result.get('success', False),
            'returncode': test_result.get('returncode', -1)
        }
    }
    
    with open('setup-report.json', 'w') as f:
        json.dump(json_report, f, indent=2)
    
    print("\nJSON report saved to: setup-report.json")
    print("Full report saved to: setup-report.txt")

if __name__ == "__main__":
    generate_report()
