#!/bin/bash

# 6G OPENRAN Lite Setup Script
# Optimized for i5 CPU with 8GB RAM
# This script sets up a minimal working environment

set -e

echo "================================================"
echo "  6G OPENRAN Lite Setup (8GB RAM Optimized)    "
echo "================================================"
echo ""

# Color codes
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check system resources
echo -e "${YELLOW}[1/7] Checking system resources...${NC}"
TOTAL_RAM=$(free -g | awk '/^Mem:/{print $2}')
CPU_CORES=$(nproc)

echo "   CPU Cores: $CPU_CORES"
echo "   Total RAM: ${TOTAL_RAM}GB"

if [ "$TOTAL_RAM" -lt 7 ]; then
    echo -e "${RED}   Warning: Less than 8GB RAM detected!${NC}"
    echo "   Some features may not work properly."
fi

# Check Python version
echo -e "${YELLOW}[2/7] Checking Python installation...${NC}"
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}   Python3 not found! Please install Python 3.8+${NC}"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d ' ' -f 2 | cut -d '.' -f 1,2)
echo "   Python version: $PYTHON_VERSION"

# Compare version properly
MAJOR=$(echo $PYTHON_VERSION | cut -d '.' -f 1)
MINOR=$(echo $PYTHON_VERSION | cut -d '.' -f 2)

if [ "$MAJOR" -lt 3 ] || ([ "$MAJOR" -eq 3 ] && [ "$MINOR" -lt 8 ]); then
    echo -e "${RED}   Python 3.8+ required!${NC}"
    exit 1
fi

echo -e "${GREEN}   ✓ Python version OK${NC}"

# Create virtual environment
echo -e "${YELLOW}[3/7] Creating virtual environment...${NC}"
if [ -d "venv" ]; then
    echo "   Virtual environment already exists, skipping..."
else
    python3 -m venv venv
    echo -e "${GREEN}   ✓ Virtual environment created${NC}"
fi

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
echo -e "${YELLOW}[4/7] Upgrading pip...${NC}"
pip install --upgrade pip setuptools wheel

# Install lightweight dependencies
echo -e "${YELLOW}[5/7] Installing lightweight dependencies...${NC}"
echo "   This may take 5-10 minutes..."
pip install -r requirements-lite.txt

# Create directory structure
echo -e "${YELLOW}[6/7] Creating directory structure...${NC}"
mkdir -p configs
mkdir -p logs
mkdir -p models/checkpoints
mkdir -p data
mkdir -p results

echo -e "${GREEN}   ✓ Directories created${NC}"

# Set environment variables for memory optimization
echo -e "${YELLOW}[7/7] Setting memory optimization...${NC}"
cat > venv/bin/activate_lite << 'EOF'
# Memory optimization for 8GB RAM
export OMP_NUM_THREADS=2
export MKL_NUM_THREADS=2
export OPENBLAS_NUM_THREADS=2
export PYTORCH_CUDA_ALLOC_CONF=max_split_size_mb:128
export TF_FORCE_GPU_ALLOW_GROWTH=true

# Disable heavy features
export DISABLE_TENSORFLOW=1
export USE_CPU_ONLY=1

echo "Memory optimization enabled for 8GB RAM"
EOF

chmod +x venv/bin/activate_lite

echo ""
echo -e "${GREEN}================================================${NC}"
echo -e "${GREEN}  Setup Complete!${NC}"
echo -e "${GREEN}================================================${NC}"
echo ""
echo "To activate the environment, run:"
echo "  source venv/bin/activate"
echo "  source venv/bin/activate_lite"
echo ""
echo "Memory Optimization Tips:"
echo "  - Close other applications before running"
echo "  - Use batch_size=8 or 16 (not 64)"
echo "  - Train one model at a time"
echo "  - Monitor RAM usage with 'htop' or 'free -h'"
echo ""
echo "Next steps:"
echo "  1. Clone the repository: git clone https://github.com/harshitthakkarec22-gif/6g-openran.git"
echo "  2. Copy the config files to your workspace"
echo "  3. Start with simple examples first"
echo ""
