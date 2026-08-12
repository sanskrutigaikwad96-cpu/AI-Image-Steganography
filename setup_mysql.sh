#!/bin/bash
# Quick MySQL Setup Script for Linux/macOS

echo "🔧 AI-Image-Steganography MySQL Setup Script"
echo "=============================================="
echo ""

# Check OS
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo "🐧 Detected Linux"
    echo ""
    echo "Step 1: Install MySQL"
    echo "  sudo apt-get update"
    echo "  sudo apt-get install mysql-server"
    echo ""
    echo "Step 2: Start MySQL"
    echo "  sudo systemctl start mysql"
    echo "  sudo systemctl enable mysql"
    echo ""
    echo "Step 3: Verify Installation"
    echo "  sudo systemctl status mysql"
    
elif [[ "$OSTYPE" == "darwin"* ]]; then
    echo "🍎 Detected macOS"
    echo ""
    echo "Step 1: Install MySQL (using Homebrew)"
    echo "  brew install mysql"
    echo ""
    echo "Step 2: Start MySQL"
    echo "  mysql.server start"
    echo ""
    echo "Step 3: Verify Installation"
    echo "  mysql.server status"
else
    echo "❓ Unknown OS. Please refer to DATABASE_SETUP.md for manual installation"
fi

echo ""
echo "Step 4: Secure MySQL"
echo "  sudo mysql_secure_installation"
echo ""
echo "Step 5: Test Connection"
echo "  python test_db_connection.py"
echo ""
echo "=============================================="
echo "✨ For detailed instructions, see: DATABASE_SETUP.md"
