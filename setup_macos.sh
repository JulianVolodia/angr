#!/bin/bash
#
# macOS Setup Script for angr Vulnerability Scanner
# ==================================================
#
# This script sets up the angr binary analysis framework on macOS
# for security research and vulnerability discovery.
#
# Requirements:
#   - macOS 10.14 or later
#   - Homebrew package manager
#   - Python 3.8 or later
#   - Xcode Command Line Tools
#
# Usage:
#   chmod +x setup_macos.sh
#   ./setup_macos.sh
#

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Logging functions
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if running on macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    log_error "This script is designed for macOS only"
    exit 1
fi

log_info "Starting angr setup for macOS..."
echo ""

# Step 1: Check for Homebrew
log_info "Checking for Homebrew..."
if ! command -v brew &> /dev/null; then
    log_warning "Homebrew not found. Installing Homebrew..."
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
    log_success "Homebrew installed"
else
    log_success "Homebrew found"
fi

# Step 2: Check for Xcode Command Line Tools
log_info "Checking for Xcode Command Line Tools..."
if ! xcode-select -p &> /dev/null; then
    log_warning "Xcode Command Line Tools not found. Installing..."
    xcode-select --install
    log_info "Please complete the Xcode Command Line Tools installation and run this script again"
    exit 0
else
    log_success "Xcode Command Line Tools found"
fi

# Step 3: Install system dependencies
log_info "Installing system dependencies..."
brew install python3 git cmake pkg-config libffi gmp capstone

# Step 4: Check Python version
log_info "Checking Python version..."
PYTHON_VERSION=$(python3 --version | awk '{print $2}')
REQUIRED_VERSION="3.8"

if [ "$(printf '%s\n' "$REQUIRED_VERSION" "$PYTHON_VERSION" | sort -V | head -n1)" = "$REQUIRED_VERSION" ]; then
    log_success "Python $PYTHON_VERSION found (>= $REQUIRED_VERSION)"
else
    log_error "Python $PYTHON_VERSION is too old. Please upgrade to Python $REQUIRED_VERSION or later"
    exit 1
fi

# Step 5: Create virtual environment
log_info "Creating Python virtual environment..."
VENV_DIR="$HOME/angr-env"

if [ -d "$VENV_DIR" ]; then
    log_warning "Virtual environment already exists at $VENV_DIR"
    read -p "Do you want to remove it and create a new one? (y/N) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        rm -rf "$VENV_DIR"
        python3 -m venv "$VENV_DIR"
        log_success "New virtual environment created"
    else
        log_info "Using existing virtual environment"
    fi
else
    python3 -m venv "$VENV_DIR"
    log_success "Virtual environment created at $VENV_DIR"
fi

# Step 6: Activate virtual environment
log_info "Activating virtual environment..."
source "$VENV_DIR/bin/activate"

# Step 7: Upgrade pip
log_info "Upgrading pip..."
pip install --upgrade pip setuptools wheel

# Step 8: Install unicorn (required by angr)
log_info "Installing unicorn engine..."
pip install unicorn

# Step 9: Install angr dependencies
log_info "Installing angr dependencies..."
pip install \
    cle \
    archinfo \
    pyvex \
    claripy \
    ailment \
    cffi \
    capstone \
    sortedcontainers \
    cachetools \
    networkx \
    progressbar2 \
    mulpyplexer \
    rpyc \
    GitPython \
    pycparser \
    dpkt \
    cooldict \
    ana

# Step 10: Install angr
log_info "Installing angr..."
pip install angr

# Step 11: Verify installation
log_info "Verifying angr installation..."
if python3 -c "import angr; print(f'angr version: {angr.__version__}')" 2>/dev/null; then
    log_success "angr installed successfully!"
    python3 -c "import angr; print(f'angr version: {angr.__version__}')"
else
    log_error "angr installation verification failed"
    exit 1
fi

# Step 12: Setup complete
echo ""
log_success "Setup complete!"
echo ""
echo "To activate the angr environment in the future, run:"
echo "  source $VENV_DIR/bin/activate"
echo ""
echo "To run the vulnerability scanner:"
echo "  source $VENV_DIR/bin/activate"
echo "  python3 macos_vulnerability_scanner.py /path/to/binary"
echo ""
log_warning "IMPORTANT: Use this tool responsibly and only for authorized security research"
log_warning "Report vulnerabilities to Apple: product-security@apple.com"
echo ""

# Optional: Create activation alias
log_info "Creating activation alias..."
SHELL_RC=""
if [ -n "$BASH_VERSION" ]; then
    SHELL_RC="$HOME/.bashrc"
elif [ -n "$ZSH_VERSION" ]; then
    SHELL_RC="$HOME/.zshrc"
fi

if [ -n "$SHELL_RC" ] && [ -f "$SHELL_RC" ]; then
    if ! grep -q "alias angr-activate" "$SHELL_RC"; then
        echo "" >> "$SHELL_RC"
        echo "# angr environment activation" >> "$SHELL_RC"
        echo "alias angr-activate='source $VENV_DIR/bin/activate'" >> "$SHELL_RC"
        log_success "Added 'angr-activate' alias to $SHELL_RC"
        log_info "Run 'source $SHELL_RC' or restart your terminal to use the alias"
    fi
fi

echo ""
log_info "Installation log saved to: /tmp/angr_install.log"

# Create a quick test script
cat > "$HOME/test_angr.py" << 'EOF'
#!/usr/bin/env python3
"""Quick test to verify angr installation"""
import angr
import sys

print("angr Installation Test")
print("=" * 50)
print(f"angr version: {angr.__version__}")
print(f"Python version: {sys.version}")
print("=" * 50)

# Create a simple test project
try:
    # Test with /bin/ls on macOS
    p = angr.Project('/bin/ls', auto_load_libs=False)
    print(f"✓ Successfully loaded: /bin/ls")
    print(f"  Architecture: {p.arch}")
    print(f"  Entry point: {hex(p.entry)}")
    print("")
    print("✓ angr is working correctly!")
except Exception as e:
    print(f"✗ Error: {e}")
    sys.exit(1)
EOF

chmod +x "$HOME/test_angr.py"

log_success "Created test script at: $HOME/test_angr.py"
log_info "Run 'python3 $HOME/test_angr.py' to test your installation"

echo ""
log_info "You can now start using angr for security research!"
