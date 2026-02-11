#!/bin/bash

# 📱 NOXA - Termux Installation Script
# Author: Nox Shadow

echo -e "\033[1;36m"
echo "========================================"
echo "   NOXA - Termux Installer"
echo "========================================"
echo -e "\033[0m"


echo -e "\033[1;33m[*] Updating Termux repositories...\033[0m"
pkg update -y && pkg upgrade -y


echo -e "\033[1;33m[*] Installing system dependencies (Python, Clang, libraries)...\033[0m"
pkg install python git clang make openssl libjpeg-turbo libcrypt libffi binutils rust -y


echo -e "\033[1;33m[*] Installing external tools (Nmap, Hydra, etc)...\033[0m"
pkg install nmap hydra sqlmap -y


echo -e "\033[1;33m[*] Installing Python libraries via pip...\033[0m"
export CARGO_BUILD_TARGET=aarch64-linux-android 
cd source || exit
pip install --upgrade pip
pip install -r requirements.txt

echo -e "\033[1;32m"
echo "========================================"
echo "   Installation Complete!"
echo "========================================"
echo -e "\033[0m"
echo "To run Noxa:"
echo "  1. cd source"
echo "  2. python main.py"
