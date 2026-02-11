#!/bin/bash

# NOXA - Quick Installation Script for Linux/Mac
# Author: nox (@nox_dev1)

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m' 

echo -e "${CYAN}"
echo "========================================"
echo "   NOXA - Quick Installation Script"
echo "========================================"
echo -e "${NC}"

if ! command -v python3 &> /dev/null; then
    echo -e "${RED}[ERROR] Python 3 is not installed!${NC}"
    echo ""
    echo "Please install Python 3.8+ using your package manager:"
    echo "  Ubuntu/Debian: sudo apt install python3 python3-pip"
    echo "  Fedora: sudo dnf install python3 python3-pip"
    echo "  Arch: sudo pacman -S python python-pip"
    echo "  macOS: brew install python3"
    echo ""
    exit 1
fi

echo -e "${GREEN}[OK] Python is installed${NC}"
python3 --version
echo ""

if ! command -v pip3 &> /dev/null; then
    echo -e "${RED}[ERROR] pip3 is not available!${NC}"
    echo ""
    exit 1
fi

echo -e "${GREEN}[OK] pip3 is available${NC}"
echo ""

cd source || exit 1

echo -e "${CYAN}"
echo "========================================"
echo "Installing Dependencies..."
echo "========================================"
echo -e "${NC}"

pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo ""
    echo -e "${RED}[ERROR] Failed to install dependencies!${NC}"
    echo ""
    exit 1
fi

echo ""
echo -e "${GREEN}"
echo "========================================"
echo "Installation Complete!"
echo "========================================"
echo -e "${NC}"
echo ""
echo "To run NOXA:"
echo "  1. cd source"
echo "  2. python3 main.py"
echo ""
echo "Optional: Install development tools"
echo "  pip3 install -r requirements-dev.txt"
echo ""
echo "Optional: Install external tools (requires sudo)"
echo "  sudo apt install nmap wireshark hydra sqlmap john"
echo ""
echo "Optional: Run security scan"
echo "  bandit -r . -ll"
echo "  safety check"
echo ""
