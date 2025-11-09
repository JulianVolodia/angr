# Windows Setup Script for angr Vulnerability Scanner
# =====================================================
#
# This script sets up the angr binary analysis framework on Windows
# for security research and vulnerability discovery.
#
# Requirements:
#   - Windows 10 or later (64-bit)
#   - PowerShell 5.1 or later
#   - Administrator privileges (for some installations)
#
# Usage:
#   Run PowerShell as Administrator, then:
#   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
#   .\setup_windows.ps1
#

# Enable strict mode
Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

# Colors for output
function Write-Info {
    param($Message)
    Write-Host "[INFO] $Message" -ForegroundColor Cyan
}

function Write-Success {
    param($Message)
    Write-Host "[SUCCESS] $Message" -ForegroundColor Green
}

function Write-Warning {
    param($Message)
    Write-Host "[WARNING] $Message" -ForegroundColor Yellow
}

function Write-Error {
    param($Message)
    Write-Host "[ERROR] $Message" -ForegroundColor Red
}

Write-Info "Starting angr setup for Windows..."
Write-Host ""

# Step 1: Check Windows version
Write-Info "Checking Windows version..."
$OSVersion = [System.Environment]::OSVersion.Version
if ($OSVersion.Major -lt 10) {
    Write-Error "Windows 10 or later is required. Current version: $OSVersion"
    exit 1
}
Write-Success "Windows version OK: $OSVersion"

# Step 2: Check for Python
Write-Info "Checking for Python 3.8+..."
$PythonCmd = $null

# Try different Python commands
foreach ($cmd in @("python", "python3", "py")) {
    try {
        $version = & $cmd --version 2>&1
        if ($version -match "Python 3\.([8-9]|[1-9][0-9])") {
            $PythonCmd = $cmd
            Write-Success "Found Python: $version"
            break
        }
    }
    catch {
        continue
    }
}

if (-not $PythonCmd) {
    Write-Warning "Python 3.8+ not found. Installing Python..."

    # Download Python installer
    $PythonUrl = "https://www.python.org/ftp/python/3.11.7/python-3.11.7-amd64.exe"
    $InstallerPath = "$env:TEMP\python-installer.exe"

    Write-Info "Downloading Python installer..."
    Invoke-WebRequest -Uri $PythonUrl -OutFile $InstallerPath

    Write-Info "Installing Python (this may take a few minutes)..."
    Start-Process -FilePath $InstallerPath -ArgumentList "/quiet", "InstallAllUsers=1", "PrependPath=1", "Include_test=0" -Wait

    # Refresh environment variables
    $env:Path = [System.Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path", "User")

    # Try to find Python again
    $PythonCmd = "python"
    Write-Success "Python installed"
}

# Step 3: Check for pip
Write-Info "Checking for pip..."
try {
    & $PythonCmd -m pip --version | Out-Null
    Write-Success "pip found"
}
catch {
    Write-Warning "pip not found. Installing pip..."
    & $PythonCmd -m ensurepip --upgrade
    Write-Success "pip installed"
}

# Step 4: Upgrade pip
Write-Info "Upgrading pip..."
& $PythonCmd -m pip install --upgrade pip setuptools wheel

# Step 5: Check for Visual C++ Build Tools (required for some packages)
Write-Info "Checking for Visual C++ Build Tools..."
$VSWhere = "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe"

if (Test-Path $VSWhere) {
    $VSInstall = & $VSWhere -latest -property installationPath
    if ($VSInstall) {
        Write-Success "Visual Studio Build Tools found at: $VSInstall"
    }
}
else {
    Write-Warning "Visual C++ Build Tools not detected."
    Write-Warning "Some packages may fail to install."
    Write-Warning "You can install from: https://visualstudio.microsoft.com/visual-cpp-build-tools/"
    Write-Warning ""
    Write-Warning "Press any key to continue anyway, or Ctrl+C to exit..."
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
}

# Step 6: Create virtual environment
Write-Info "Creating Python virtual environment..."
$VenvPath = "$env:USERPROFILE\angr-env"

if (Test-Path $VenvPath) {
    Write-Warning "Virtual environment already exists at $VenvPath"
    $response = Read-Host "Remove and recreate? (y/N)"
    if ($response -eq 'y' -or $response -eq 'Y') {
        Remove-Item -Recurse -Force $VenvPath
        & $PythonCmd -m venv $VenvPath
        Write-Success "New virtual environment created"
    }
    else {
        Write-Info "Using existing virtual environment"
    }
}
else {
    & $PythonCmd -m venv $VenvPath
    Write-Success "Virtual environment created at $VenvPath"
}

# Step 7: Activate virtual environment
Write-Info "Activating virtual environment..."
$ActivateScript = "$VenvPath\Scripts\Activate.ps1"

if (Test-Path $ActivateScript) {
    & $ActivateScript
    Write-Success "Virtual environment activated"
}
else {
    Write-Error "Failed to find activation script"
    exit 1
}

# Step 8: Install angr dependencies
Write-Info "Installing angr dependencies (this may take 10-15 minutes)..."
Write-Info "Please be patient..."

# Install unicorn first (required by angr)
Write-Info "Installing unicorn engine..."
& python -m pip install unicorn

# Install other dependencies
Write-Info "Installing core dependencies..."
$dependencies = @(
    "capstone",
    "cffi",
    "sortedcontainers",
    "cachetools",
    "networkx",
    "progressbar2",
    "mulpyplexer",
    "rpyc",
    "GitPython",
    "pycparser",
    "dpkt"
)

foreach ($pkg in $dependencies) {
    Write-Info "Installing $pkg..."
    & python -m pip install $pkg
}

# Step 9: Install angr-specific packages
Write-Info "Installing angr-specific packages..."
$angrPackages = @(
    "archinfo",
    "pyvex",
    "claripy",
    "cle",
    "ailment"
)

foreach ($pkg in $angrPackages) {
    Write-Info "Installing $pkg..."
    & python -m pip install $pkg
}

# Step 10: Install angr
Write-Info "Installing angr..."
& python -m pip install angr

# Step 11: Verify installation
Write-Info "Verifying angr installation..."
$TestScript = @"
import angr
import sys
print(f'angr version: {angr.__version__}')
print(f'Python version: {sys.version}')
print('angr installation successful!')
"@

$TestScript | & python -

if ($LASTEXITCODE -eq 0) {
    Write-Success "angr installed successfully!"
}
else {
    Write-Error "angr installation verification failed"
    exit 1
}

# Step 12: Create test script
Write-Info "Creating test script..."
$TestScriptPath = "$env:USERPROFILE\test_angr.py"
$TestPyScript = @"
#!/usr/bin/env python3
"""Quick test to verify angr installation on Windows"""
import angr
import sys
import os

print("angr Installation Test - Windows")
print("=" * 50)
print(f"angr version: {angr.__version__}")
print(f"Python version: {sys.version}")
print("=" * 50)

# Test with Windows system binary
test_binary = r"C:\Windows\System32\notepad.exe"
if os.path.exists(test_binary):
    try:
        p = angr.Project(test_binary, auto_load_libs=False)
        print(f"✓ Successfully loaded: {test_binary}")
        print(f"  Architecture: {p.arch}")
        print(f"  Entry point: {hex(p.entry)}")
        print("")
        print("✓ angr is working correctly on Windows!")
    except Exception as e:
        print(f"✗ Error: {e}")
        sys.exit(1)
else:
    print(f"Test binary not found: {test_binary}")
    print("But angr appears to be installed correctly!")
"@

$TestPyScript | Out-File -FilePath $TestScriptPath -Encoding UTF8
Write-Success "Created test script at: $TestScriptPath"

# Step 13: Create activation helper
Write-Info "Creating activation helper script..."
$HelperPath = "$env:USERPROFILE\activate-angr.bat"
$HelperScript = "@echo off`r`ncall `"$VenvPath\Scripts\activate.bat`"`r`necho angr environment activated!`r`n"
$HelperScript | Out-File -FilePath $HelperPath -Encoding ASCII
Write-Success "Created activation helper: $HelperPath"

# Step 14: Summary
Write-Host ""
Write-Success "Setup complete!"
Write-Host ""
Write-Host "To activate the angr environment in the future:" -ForegroundColor Cyan
Write-Host "  $VenvPath\Scripts\Activate.ps1" -ForegroundColor Yellow
Write-Host "  or run: $HelperPath" -ForegroundColor Yellow
Write-Host ""
Write-Host "To test your installation:" -ForegroundColor Cyan
Write-Host "  python $TestScriptPath" -ForegroundColor Yellow
Write-Host ""
Write-Host "To run the vulnerability scanner:" -ForegroundColor Cyan
Write-Host "  python cross_platform_vulnerability_scanner.py C:\path\to\binary.exe" -ForegroundColor Yellow
Write-Host ""
Write-Warning "IMPORTANT: Use this tool responsibly and only for authorized security research"
Write-Warning "Report Windows vulnerabilities to: https://msrc.microsoft.com/report"
Write-Host ""

# Run test automatically
Write-Info "Running installation test..."
& python $TestScriptPath

Write-Host ""
Write-Success "All done! Happy hunting (responsibly)!"
