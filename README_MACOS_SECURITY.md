# angr for macOS Security Research

This repository contains tools and scripts for using angr to perform security research on macOS binaries.

## 🔒 Purpose

This toolkit is designed for **authorized security research** to help identify and responsibly disclose vulnerabilities in macOS software. It is intended to improve the overall security of macOS systems.

## 📋 Contents

- `macos_vulnerability_scanner.py` - Automated vulnerability scanner for macOS binaries
- `setup_macos.sh` - Installation script for macOS
- `examples/macos_vuln_examples.py` - Educational examples of vulnerability detection
- `VULNERABILITY_RESEARCH.md` - Comprehensive guide for responsible vulnerability research

## 🚀 Quick Start

### 1. Install

```bash
chmod +x setup_macos.sh
./setup_macos.sh
```

### 2. Activate Environment

```bash
source ~/angr-env/bin/activate
# or
angr-activate
```

### 3. Scan a Binary

```bash
python3 macos_vulnerability_scanner.py /path/to/binary
```

## 📚 Documentation

See [VULNERABILITY_RESEARCH.md](VULNERABILITY_RESEARCH.md) for:
- Detailed usage instructions
- Examples of vulnerability detection
- Responsible disclosure guidelines
- Legal and ethical considerations

## 🎯 What Can You Find?

The scanner can detect:

| Vulnerability | Description | Severity |
|--------------|-------------|----------|
| Buffer Overflow | Unbounded memory writes | Critical/High |
| Format String | User-controlled format strings | High |
| Use-After-Free | Memory access after deallocation | Critical |
| Integer Overflow | Arithmetic overflows in size calculations | Medium/High |
| Control Flow Hijacking | Unconstrained execution paths | Critical |

## ⚖️ Legal & Ethical Use

### ✅ Authorized Uses

- Security research on your own systems
- Analysis of open-source software
- Participation in bug bounty programs
- Academic research and education
- Testing with explicit written permission

### ❌ Prohibited Uses

- Attacking systems without authorization
- Exploiting vulnerabilities maliciously
- Accessing or stealing user data
- Creating malware or attack tools
- Violating any laws or regulations

## 📝 Responsible Disclosure

If you find a vulnerability in macOS or Apple software:

1. **Document** the vulnerability thoroughly
2. **Report** to Apple: product-security@apple.com
3. **Wait** for Apple to investigate and patch (typically 30-90 days)
4. **Coordinate** public disclosure with Apple

Apple Security Policy: https://support.apple.com/en-us/HT201220

## 🏆 Apple Security Bounty

Apple offers rewards for qualifying vulnerabilities:

- Range: $5,000 - $1,000,000+
- Program details: https://developer.apple.com/security-bounty/

## 📖 Examples

### Basic Scan

```bash
python3 macos_vulnerability_scanner.py /usr/bin/some_binary -v
```

### Complete Analysis

```bash
python3 examples/macos_vuln_examples.py /usr/bin/some_binary 5
```

### Custom Analysis

```python
import angr

# Load binary
project = angr.Project('/path/to/binary', auto_load_libs=False)

# Build CFG
cfg = project.analyses.CFGFast()

# Find dangerous functions
for func in cfg.functions.values():
    if 'strcpy' in str(func.name).lower():
        print(f"Found strcpy at {hex(func.addr)}")
```

## 🛠️ Requirements

- macOS 10.14 or later
- Python 3.8+
- Homebrew
- Xcode Command Line Tools

## 📚 Resources

### angr Documentation
- Official Docs: http://docs.angr.io/
- API Reference: http://angr.io/api-doc/
- Examples: https://github.com/angr/angr-doc/tree/master/examples

### Security Research
- OWASP: https://owasp.org/
- CWE: https://cwe.mitre.org/
- CVE: https://cve.mitre.org/

### Apple Security
- Security Updates: https://support.apple.com/en-us/HT201222
- Security Bounty: https://developer.apple.com/security-bounty/
- Disclosure: https://support.apple.com/en-us/HT201220

## ⚠️ Disclaimer

This toolkit is provided for **educational and authorized security research purposes only**. The authors and contributors are not responsible for any misuse or damage caused by this software. Users must comply with all applicable laws and regulations.

**By using this toolkit, you agree to:**
- Only use it on systems you own or have explicit permission to test
- Follow responsible disclosure practices
- Not use findings for malicious purposes
- Comply with all applicable laws

## 📄 License

This project uses the angr framework, which is licensed under the BSD 2-Clause License.

## 🤝 Contributing

If you'd like to contribute improvements to this toolkit:
1. Ensure your changes promote responsible security research
2. Document your additions thoroughly
3. Follow ethical guidelines
4. Test on authorized systems only

## 📞 Contact

For issues with angr: https://github.com/angr/angr/issues

For Apple security reports: product-security@apple.com

---

**Remember**: Security research is about making systems safer for everyone. Always act responsibly and ethically.
