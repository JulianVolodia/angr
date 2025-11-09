# Cross-Platform Vulnerability Research Toolkit

**Universal vulnerability scanner for Windows, macOS, Linux, and other platforms using angr**

---

## 🌍 Overview

This toolkit provides comprehensive vulnerability scanning capabilities across multiple platforms and binary formats. It uses the powerful angr binary analysis framework to detect security vulnerabilities in executables regardless of the operating system or architecture.

### Supported Platforms

| Platform | Binary Format | Status | Vendor |
|----------|--------------|--------|--------|
| **Windows** | PE (Portable Executable) | ✅ Full Support | Microsoft |
| **macOS** | Mach-O | ✅ Full Support | Apple |
| **iOS** | Mach-O | ✅ Full Support | Apple |
| **Linux** | ELF | ✅ Full Support | Various |
| **Android** | ELF | ✅ Full Support | Google |
| **Unix** | ELF | ✅ Full Support | Various |

### Supported Architectures

- x86 (32-bit)
- x86-64 (64-bit)
- ARM
- ARM64 (AArch64)
- MIPS
- PowerPC

---

## 🚀 Quick Start

### Installation

#### Windows

```batch
# Option 1: Double-click
setup_windows.bat

# Option 2: PowerShell
.\setup_windows.ps1
```

#### macOS / Linux

```bash
# Make executable and run
chmod +x setup_macos.sh
./setup_macos.sh

# Activate environment
source ~/angr-env/bin/activate
```

### Running a Scan

```bash
# Universal scanner (auto-detects platform)
python3 run_scanner.py /path/to/binary

# Platform-specific scanners
python3 cross_platform_vulnerability_scanner.py /path/to/binary
python3 macos_vulnerability_scanner.py /usr/bin/app      # macOS only
```

---

## 📦 What's Included

### Core Scanners

1. **`cross_platform_vulnerability_scanner.py`** - Universal scanner
   - Auto-detects binary format (PE/Mach-O/ELF)
   - Platform-specific vulnerability detection
   - Windows-specific API checks
   - macOS-specific security checks
   - Cross-platform memory safety analysis

2. **`macos_vulnerability_scanner.py`** - macOS specialized scanner
   - Optimized for macOS binaries
   - Apple-specific vulnerability patterns
   - Keychain and entitlement analysis

3. **`run_scanner.py`** - Unified entry point
   - User-friendly interface
   - Auto-detection of binary type
   - Intelligent scanner selection
   - Platform-specific disclosure information

### Setup Scripts

| Platform | Script | Description |
|----------|--------|-------------|
| **Windows** | `setup_windows.ps1` | PowerShell setup script |
| | `setup_windows.bat` | Batch file wrapper |
| **macOS** | `setup_macos.sh` | Bash setup script |
| **Linux** | `setup_macos.sh` | Same script works for Linux |

### Documentation

- **`RESPONSIBLE_DISCLOSURE_GUIDE.md`** - Complete disclosure guide
  - Microsoft (Windows) reporting
  - Apple (macOS/iOS) reporting
  - Google (Chrome/Android) reporting
  - Linux distribution contacts
  - Universal vulnerability report template

- **`VULNERABILITY_RESEARCH.md`** - Research methodology
  - Vulnerability detection techniques
  - angr usage examples
  - Legal and ethical guidelines

- **`README_MACOS_SECURITY.md`** - macOS-specific guide

### Examples

- **`examples/macos_vuln_examples.py`** - Educational examples
  - Buffer overflow detection
  - Format string vulnerabilities
  - Integer overflow checks
  - Complete analysis workflow

---

## 🔍 Vulnerability Detection

### What the Scanner Finds

| Vulnerability Type | Detection Method | Platforms | Severity |
|-------------------|-----------------|-----------|----------|
| **Buffer Overflow** | Symbolic execution + unconstrained state detection | All | CRITICAL |
| **Format String** | Printf-family function analysis | All | HIGH |
| **Use-After-Free** | Memory allocation tracking | All | CRITICAL |
| **Integer Overflow** | Arithmetic operation analysis | All | MEDIUM-HIGH |
| **Unsafe APIs** | Dangerous function identification (strcpy, gets, etc.) | All | HIGH |
| **Windows API Misuse** | lstrcpy, CreateProcess, WinExec analysis | Windows | HIGH |
| **Command Injection** | system(), exec(), popen() detection | All | CRITICAL |
| **Control Flow Hijacking** | Unconstrained execution detection | All | CRITICAL |

### How It Works

```
1. Binary Loading
   ↓
2. Format Detection (PE/Mach-O/ELF)
   ↓
3. Control Flow Graph (CFG) Construction
   ↓
4. Dangerous Function Identification
   ↓
5. Symbolic Execution (if not quick mode)
   ↓
6. Platform-Specific Checks
   ↓
7. Report Generation
```

---

## 💻 Usage Examples

### Basic Scan

```bash
# Windows
python3 run_scanner.py C:\Windows\System32\notepad.exe

# macOS
python3 run_scanner.py /Applications/Calculator.app/Contents/MacOS/Calculator

# Linux
python3 run_scanner.py /usr/bin/ls
```

### Scan Modes

```bash
# Quick scan (skip symbolic execution, ~30 seconds)
python3 run_scanner.py /path/to/binary --quick

# Standard scan (default, ~2-5 minutes)
python3 run_scanner.py /path/to/binary

# Deep scan (thorough symbolic execution, ~10-30 minutes)
python3 run_scanner.py /path/to/binary --deep
```

### Output Options

```bash
# Verbose output (detailed logging)
python3 run_scanner.py /path/to/binary -v

# Save report to file
python3 run_scanner.py /path/to/binary -o report.txt

# JSON output
python3 run_scanner.py /path/to/binary --json -o report.json
```

### Example: Scanning Windows DLL

```bash
python3 cross_platform_vulnerability_scanner.py C:\Windows\System32\kernel32.dll -v -o kernel32_report.txt
```

### Example: Scanning Android Native Library

```bash
# Extract from APK first
unzip app.apk lib/arm64-v8a/libnative.so

# Scan the native library
python3 run_scanner.py lib/arm64-v8a/libnative.so --deep -o android_report.json --json
```

---

## 📋 Report Example

```
================================================================================
Cross-Platform Vulnerability Scan Report
================================================================================
Binary: /usr/bin/some_app
Scan Date: 2024-01-15 14:30:22

Platform Information:
--------------------------------------------------------------------------------
  Format: MachO
  Architecture: X86
  Platform: macOS/iOS
  Vendor: Apple
  Entry_point: 0x100001000
  Base_address: 0x100000000

Vulnerability Summary:
  CRITICAL: 2 | HIGH: 5 | MEDIUM: 8 | LOW: 3 | INFO: 1

CRITICAL Severity Issues:
--------------------------------------------------------------------------------

1. UNCONSTRAINED_EXECUTION
   Description: Unconstrained state detected - potential control flow hijacking
   Address: 0x100003a45
   Note: Attacker may control instruction pointer

2. UNSAFE_STRING_OPERATION
   Description: Unbounded string operation detected
   Address: 0x100002f12
   Recommendation: Use bounded string functions (strncpy, strlcpy, etc.)

================================================================================
Responsible Disclosure Information
================================================================================
Platform: macOS/iOS
Security Contact: product-security@apple.com
Reporting Portal: https://support.apple.com/en-us/HT201220
Bug Bounty: https://developer.apple.com/security-bounty/
Potential Rewards: $5,000 - $1,000,000+
Disclosure Timeline: 90 days standard disclosure
```

---

## 🎯 Platform-Specific Examples

### Windows

```bash
# Scan system executable
python3 run_scanner.py C:\Windows\System32\cmd.exe -v

# Scan third-party application
python3 run_scanner.py "C:\Program Files\SomeApp\app.exe" -o windows_report.txt

# Scan DLL for unsafe APIs
python3 cross_platform_vulnerability_scanner.py C:\path\to\library.dll --quick
```

### macOS

```bash
# Scan system utility
python3 run_scanner.py /usr/bin/curl -v

# Scan application bundle
python3 run_scanner.py /Applications/Safari.app/Contents/MacOS/Safari --deep

# Scan framework
python3 run_scanner.py /System/Library/Frameworks/WebKit.framework/WebKit
```

### Linux

```bash
# Scan setuid binary (interesting for privilege escalation)
python3 run_scanner.py /usr/bin/sudo --deep -o sudo_analysis.txt

# Scan shared library
python3 run_scanner.py /lib/x86_64-linux-gnu/libc.so.6 --quick

# Scan custom application
python3 run_scanner.py ./my_app -v
```

---

## 📞 Responsible Disclosure

### Where to Report

| Platform | Contact | Portal | Bounty |
|----------|---------|--------|--------|
| **Windows** | secure@microsoft.com | [MSRC](https://msrc.microsoft.com/report) | $500 - $250,000+ |
| **macOS/iOS** | product-security@apple.com | [Apple Security](https://support.apple.com/en-us/HT201220) | $5,000 - $1,000,000+ |
| **Chrome** | chrome-security@google.com | [Google VRP](https://bughunters.google.com/) | $500 - $150,000+ |
| **Android** | security@android.com | [Android Security](https://source.android.com/security) | $500 - $150,000+ |
| **Linux** | Varies by distro | See distro security page | Usually none |

### Disclosure Process

1. **Document** - Create detailed technical report
2. **Report** - Email vendor security team
3. **Wait** - Allow 90 days for patch development
4. **Coordinate** - Work with vendor on disclosure
5. **Publish** - After patch release (optional)

**See `RESPONSIBLE_DISCLOSURE_GUIDE.md` for complete instructions.**

---

## ⚖️ Legal & Ethical Use

### ✅ Authorized Use

- Your own systems and software
- Bug bounty programs
- Security research with permission
- Educational purposes (on test systems)
- Open-source software analysis

### ❌ Prohibited

- Unauthorized system access
- Attacking production systems
- Malicious exploitation
- Data theft or privacy violations
- Selling vulnerabilities to malicious actors

### Important

This toolkit is for **authorized security research only**. Always:
- Obtain permission before testing
- Respect user privacy
- Follow responsible disclosure
- Comply with all laws

---

## 🛠️ Advanced Usage

### Custom Analysis with Python API

```python
from cross_platform_vulnerability_scanner import CrossPlatformVulnerabilityScanner

# Create scanner
scanner = CrossPlatformVulnerabilityScanner('/path/to/binary', verbose=True)

# Run specific checks
dangerous_funcs = scanner.identify_dangerous_functions()
buffer_overflows = scanner.check_buffer_overflow(max_paths=200)
windows_vulns = scanner.check_windows_specific()  # Windows only

# Generate custom report
report = scanner.generate_report(format='json')
print(report)
```

### Batch Scanning

```bash
# Scan multiple binaries
for binary in /usr/bin/*; do
    echo "Scanning $binary..."
    python3 run_scanner.py "$binary" --quick -o "reports/$(basename $binary).txt"
done
```

### Integration with CI/CD

```yaml
# .github/workflows/security-scan.yml
name: Security Scan
on: [push]
jobs:
  scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Setup angr
        run: |
          pip install angr
      - name: Scan binary
        run: |
          python3 run_scanner.py ./build/app --quick -o security_report.txt
      - name: Upload report
        uses: actions/upload-artifact@v2
        with:
          name: security-report
          path: security_report.txt
```

---

## 🔧 Troubleshooting

### Common Issues

**"angr not found"**
```bash
# Activate virtual environment
source ~/angr-env/bin/activate  # macOS/Linux
# or
call angr-env\Scripts\activate.bat  # Windows
```

**"Binary not supported"**
- Check if file is actually executable: `file /path/to/binary`
- Try with `--verbose` flag for more details

**"Symbolic execution timeout"**
- Use `--quick` mode for faster results
- Reduce complexity with smaller input sizes

**Windows: "Visual C++ required"**
- Install Visual C++ Build Tools
- Download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/

### Performance Tips

1. **Quick Mode**: Use `--quick` to skip symbolic execution (10x faster)
2. **Deep Mode**: Only use `--deep` for critical binaries
3. **Parallel Scanning**: Run multiple scanners in parallel for batch jobs
4. **Resource Limits**: Set PYTHONHASHSEED for reproducibility

---

## 📚 Additional Resources

### angr Documentation
- Official Docs: http://docs.angr.io/
- API Reference: http://angr.io/api-doc/
- Examples: https://github.com/angr/angr-doc/tree/master/examples

### Security Resources
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- CWE Database: https://cwe.mitre.org/
- CVE Database: https://cve.mitre.org/
- CVSS Calculator: https://www.first.org/cvss/calculator/3.1

### Vendor Resources
- Microsoft MSRC: https://msrc.microsoft.com/
- Apple Security: https://support.apple.com/en-us/HT201220
- Google VRP: https://bughunters.google.com/
- Linux CVE: https://www.linuxfoundation.org/

---

## 🤝 Contributing

This is a security research toolkit. Contributions should:
- Promote responsible disclosure
- Improve detection accuracy
- Support additional platforms
- Enhance documentation

---

## 📄 License

This project uses the angr framework (BSD 2-Clause License).

---

## ⚠️ Disclaimer

This toolkit is provided for **educational and authorized security research purposes only**. Users are responsible for:
- Obtaining proper authorization
- Complying with all applicable laws
- Following responsible disclosure practices
- Respecting user privacy

The authors and contributors are not responsible for misuse.

---

## 📞 Support

- **angr Issues**: https://github.com/angr/angr/issues
- **Documentation**: See included `.md` files
- **Security Contacts**: See `RESPONSIBLE_DISCLOSURE_GUIDE.md`

---

**Remember: Security research should make the world safer for everyone. Always act responsibly and ethically.**

---

*Last Updated: 2024*
*Version: 1.0*
