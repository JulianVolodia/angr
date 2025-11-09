#!/usr/bin/env python3
"""
Universal Vulnerability Scanner Runner
=======================================

Unified entry point for running vulnerability scans on any platform.
Automatically detects the current platform and runs appropriate scans.

Usage:
    python3 run_scanner.py <binary> [options]

Supports:
    - Windows PE files
    - macOS Mach-O files
    - Linux ELF files
    - Cross-platform analysis
"""

import sys
import os
import platform
import argparse
from pathlib import Path

# Add current directory to Python path
sys.path.insert(0, str(Path(__file__).parent))


def check_dependencies():
    """Check if angr is installed."""
    try:
        import angr
        return True
    except ImportError:
        return False


def print_banner():
    """Print welcome banner."""
    banner = r"""
    ╔═══════════════════════════════════════════════════════════════╗
    ║                                                               ║
    ║   Universal Vulnerability Scanner                             ║
    ║   Powered by angr Binary Analysis Framework                   ║
    ║                                                               ║
    ║   Supports: Windows | macOS | Linux | Android | iOS          ║
    ║                                                               ║
    ╚═══════════════════════════════════════════════════════════════╝
    """
    print(banner)
    print(f"    Running on: {platform.system()} {platform.release()}")
    print(f"    Python: {sys.version.split()[0]}")
    print()


def detect_binary_format(binary_path):
    """
    Detect binary format by reading magic bytes.

    Returns:
        str: 'PE', 'MachO', 'ELF', or 'Unknown'
    """
    try:
        with open(binary_path, 'rb') as f:
            magic = f.read(4)

            # PE (Windows)
            if magic[:2] == b'MZ':
                return 'PE'

            # ELF (Linux/Unix)
            if magic == b'\x7fELF':
                return 'ELF'

            # Mach-O (macOS/iOS)
            # 32-bit: 0xFEEDFACE, 64-bit: 0xFEEDFACF
            # Universal: 0xCAFEBABE, 0xBEBAFECA
            if magic in [b'\xfe\xed\xfa\xce', b'\xfe\xed\xfa\xcf',
                        b'\xca\xfe\xba\xbe', b'\xbe\xba\xfe\xca',
                        b'\xcf\xfa\xed\xfe', b'\xce\xfa\xed\xfe']:
                return 'MachO'

            return 'Unknown'
    except Exception as e:
        print(f"Error detecting binary format: {e}")
        return 'Unknown'


def get_platform_info(binary_format):
    """Get platform information based on binary format."""
    platform_map = {
        'PE': {
            'name': 'Windows',
            'vendor': 'Microsoft',
            'disclosure': 'https://msrc.microsoft.com/report',
            'bounty': 'https://www.microsoft.com/en-us/msrc/bounty'
        },
        'MachO': {
            'name': 'macOS/iOS',
            'vendor': 'Apple',
            'disclosure': 'https://support.apple.com/en-us/HT201220',
            'bounty': 'https://developer.apple.com/security-bounty/'
        },
        'ELF': {
            'name': 'Linux/Unix',
            'vendor': 'Various',
            'disclosure': 'Depends on distribution',
            'bounty': 'Limited'
        },
        'Unknown': {
            'name': 'Unknown',
            'vendor': 'Unknown',
            'disclosure': 'Unknown',
            'bounty': 'Unknown'
        }
    }
    return platform_map.get(binary_format, platform_map['Unknown'])


def run_scanner(binary_path, args):
    """Run the appropriate scanner based on binary format."""
    binary_format = detect_binary_format(binary_path)
    platform_info = get_platform_info(binary_format)

    print(f"[+] Binary Format: {binary_format}")
    print(f"[+] Target Platform: {platform_info['name']}")
    print(f"[+] Vendor: {platform_info['vendor']}")
    print()

    # Import and run the cross-platform scanner
    try:
        from cross_platform_vulnerability_scanner import CrossPlatformVulnerabilityScanner

        print("[*] Starting vulnerability scan...")
        print(f"[*] Mode: {'Quick' if args.quick else 'Deep' if args.deep else 'Standard'}")
        print()

        scanner = CrossPlatformVulnerabilityScanner(binary_path, verbose=args.verbose)
        report = scanner.scan(quick=args.quick, deep=args.deep)

        # Save or display report
        if args.output:
            report_format = 'json' if args.json else 'text'
            final_report = scanner.generate_report(format=report_format)

            with open(args.output, 'w') as f:
                f.write(final_report)
            print(f"\n[+] Report saved to: {args.output}")
        else:
            print(report)

        # Print disclosure information
        print("\n" + "=" * 70)
        print("RESPONSIBLE DISCLOSURE")
        print("=" * 70)
        print(f"Report vulnerabilities to: {platform_info['vendor']}")
        print(f"Disclosure Portal: {platform_info['disclosure']}")
        print(f"Bug Bounty: {platform_info['bounty']}")
        print("\nSee RESPONSIBLE_DISCLOSURE_GUIDE.md for detailed instructions.")
        print("=" * 70)

    except ImportError as e:
        print(f"[!] Error: Could not import scanner module: {e}")
        print("[!] Make sure cross_platform_vulnerability_scanner.py is in the same directory")
        sys.exit(1)
    except Exception as e:
        print(f"[!] Error during scan: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='Universal Vulnerability Scanner for Windows, macOS, and Linux',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Scan Windows PE file
  python3 run_scanner.py C:\\Windows\\System32\\notepad.exe

  # Scan macOS binary
  python3 run_scanner.py /usr/bin/some_app

  # Scan Linux ELF binary
  python3 run_scanner.py /usr/bin/ls

  # Quick scan (faster)
  python3 run_scanner.py /path/to/binary --quick

  # Deep scan (more thorough)
  python3 run_scanner.py /path/to/binary --deep

  # Save report
  python3 run_scanner.py /path/to/binary -o report.txt

  # JSON output
  python3 run_scanner.py /path/to/binary --json -o report.json

Disclosure Resources:
  - Microsoft: https://msrc.microsoft.com/report
  - Apple: https://support.apple.com/en-us/HT201220
  - Google: https://bughunters.google.com/
  - See RESPONSIBLE_DISCLOSURE_GUIDE.md for more
        """
    )

    parser.add_argument('binary', help='Path to the binary to scan')
    parser.add_argument('-v', '--verbose', action='store_true',
                       help='Enable verbose output')
    parser.add_argument('-q', '--quick', action='store_true',
                       help='Quick scan (skip symbolic execution)')
    parser.add_argument('-d', '--deep', action='store_true',
                       help='Deep scan (more thorough symbolic execution)')
    parser.add_argument('-o', '--output', help='Output report to file')
    parser.add_argument('--json', action='store_true',
                       help='Output in JSON format')

    args = parser.parse_args()

    # Print banner
    print_banner()

    # Check dependencies
    print("[*] Checking dependencies...")
    if not check_dependencies():
        print("[!] Error: angr is not installed!")
        print()
        print("Please run the setup script for your platform:")
        if platform.system() == 'Windows':
            print("  setup_windows.bat")
        elif platform.system() == 'Darwin':
            print("  ./setup_macos.sh")
        else:
            print("  ./setup_macos.sh  # Works for Linux too")
        sys.exit(1)

    print("[+] angr is installed")
    print()

    # Check if binary exists
    if not os.path.exists(args.binary):
        print(f"[!] Error: Binary not found: {args.binary}")
        sys.exit(1)

    # Run scanner
    run_scanner(args.binary, args)


if __name__ == '__main__':
    main()
