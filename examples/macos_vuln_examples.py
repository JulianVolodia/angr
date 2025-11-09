#!/usr/bin/env python3
"""
macOS Vulnerability Detection Examples using angr
==================================================

This file contains practical examples of using angr to detect
various types of vulnerabilities in macOS binaries.

Author: Security Research
License: BSD-2-Clause (same as angr)
"""

import angr
import claripy
import logging
from typing import List, Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class VulnerabilityDetector:
    """Collection of vulnerability detection techniques using angr."""

    def __init__(self, binary_path: str):
        """Initialize with a binary path."""
        self.binary_path = binary_path
        self.project = angr.Project(binary_path, auto_load_libs=False)

    def detect_buffer_overflow_simple(self) -> bool:
        """
        Simple buffer overflow detection using symbolic execution.

        Returns:
            True if potential buffer overflow detected
        """
        logger.info("Running simple buffer overflow detection...")

        # Create symbolic input
        input_size = 256
        symbolic_input = claripy.BVS('input', input_size * 8)

        # Setup initial state
        state = self.project.factory.entry_state(
            stdin=angr.SimFile,
            add_options={angr.options.TRACK_MEMORY_ACTIONS}
        )

        # Make stdin symbolic
        state.posix.stdin.content = [[symbolic_input]]
        state.posix.stdin.pos = 0

        # Create simulation manager
        simgr = self.project.factory.simulation_manager(state)

        # Explore with limits
        try:
            simgr.run(n=100)  # Limit to 100 steps

            # Check for unconstrained states (potential overflow)
            if simgr.unconstrained:
                logger.warning(f"Found {len(simgr.unconstrained)} unconstrained states!")
                logger.warning("This indicates potential buffer overflow or control flow hijacking")
                return True

            # Check for crashed states
            if simgr.errored:
                logger.warning(f"Found {len(simgr.errored)} crashed states!")
                for err_state in simgr.errored:
                    logger.warning(f"Crash: {err_state.error}")
                return True

        except Exception as e:
            logger.error(f"Error during symbolic execution: {e}")

        logger.info("No obvious buffer overflow detected")
        return False

    def detect_format_string_vuln(self) -> List[int]:
        """
        Detect potential format string vulnerabilities.

        Returns:
            List of addresses where printf-family functions are called
        """
        logger.info("Detecting format string vulnerabilities...")

        vulnerable_addrs = []
        cfg = self.project.analyses.CFGFast()

        # Printf family functions that can have format string vulns
        dangerous_funcs = [
            'printf', 'fprintf', 'sprintf', 'snprintf',
            'vprintf', 'vfprintf', 'vsprintf', 'vsnprintf'
        ]

        for func in cfg.functions.values():
            # Check if function name matches dangerous functions
            if any(df in str(func.name).lower() for df in dangerous_funcs):
                vulnerable_addrs.append(func.addr)
                logger.info(f"Found potential format string vuln at {func.name}: {hex(func.addr)}")

        return vulnerable_addrs

    def detect_dangerous_strcpy(self) -> List[int]:
        """
        Detect uses of unsafe string functions like strcpy.

        Returns:
            List of addresses where dangerous functions are called
        """
        logger.info("Detecting dangerous string operations...")

        dangerous_addrs = []
        cfg = self.project.analyses.CFGFast()

        # Dangerous string functions
        dangerous_funcs = ['strcpy', 'strcat', 'gets', 'sprintf']

        for func in cfg.functions.values():
            if any(df in str(func.name).lower() for df in dangerous_funcs):
                dangerous_addrs.append(func.addr)
                logger.warning(f"Found dangerous function: {func.name} at {hex(func.addr)}")

        return dangerous_addrs

    def analyze_memory_operations(self):
        """
        Analyze memory allocation and deallocation for potential issues.

        This can help identify use-after-free, double-free, and memory leak issues.
        """
        logger.info("Analyzing memory operations...")

        cfg = self.project.analyses.CFGFast()

        malloc_sites = []
        free_sites = []

        for func in cfg.functions.values():
            if 'malloc' in str(func.name).lower() or 'calloc' in str(func.name).lower():
                malloc_sites.append(func.addr)
            elif 'free' in str(func.name).lower():
                free_sites.append(func.addr)

        logger.info(f"Found {len(malloc_sites)} allocation sites")
        logger.info(f"Found {len(free_sites)} deallocation sites")

        if len(free_sites) > len(malloc_sites):
            logger.warning("More frees than allocations - potential double-free vulnerability")
        elif len(malloc_sites) > len(free_sites):
            logger.warning("More allocations than frees - potential memory leak")

    def find_user_input_sources(self) -> List[int]:
        """
        Find locations where user input is received.

        Returns:
            List of addresses where input functions are called
        """
        logger.info("Finding user input sources...")

        input_sources = []
        cfg = self.project.analyses.CFGFast()

        # Functions that receive user input
        input_funcs = [
            'read', 'fread', 'gets', 'fgets',
            'scanf', 'fscanf', 'sscanf',
            'recv', 'recvfrom', 'recvmsg'
        ]

        for func in cfg.functions.values():
            if any(inp in str(func.name).lower() for inp in input_funcs):
                input_sources.append(func.addr)
                logger.info(f"Found input source: {func.name} at {hex(func.addr)}")

        return input_sources

    def perform_backward_slice(self, target_addr: int):
        """
        Perform backward slicing from a target address.

        This helps understand what code affects a particular point,
        useful for vulnerability analysis.

        Args:
            target_addr: Address to slice from
        """
        logger.info(f"Performing backward slice from {hex(target_addr)}...")

        try:
            cfg = self.project.analyses.CFGFast()
            slice_result = self.project.analyses.BackwardSlice(cfg, target_addr)

            logger.info(f"Slice contains {len(slice_result.runs)} basic blocks")
            return slice_result

        except Exception as e:
            logger.error(f"Backward slice failed: {e}")
            return None

    def check_integer_overflow(self) -> List[dict]:
        """
        Check for potential integer overflow vulnerabilities.

        Returns:
            List of potential integer overflow locations
        """
        logger.info("Checking for integer overflow vulnerabilities...")

        findings = []
        cfg = self.project.analyses.CFGFast()

        for func in cfg.functions.values():
            try:
                for block in func.blocks:
                    # Look for arithmetic operations
                    vex_block = self.project.factory.block(block.addr).vex

                    for stmt in vex_block.statements:
                        # Check for add, multiply operations
                        if hasattr(stmt, 'data') and hasattr(stmt.data, 'op'):
                            if 'Add' in stmt.data.op or 'Mul' in stmt.data.op:
                                findings.append({
                                    'addr': hex(block.addr),
                                    'operation': stmt.data.op,
                                    'function': func.name
                                })
            except Exception:
                continue

        logger.info(f"Found {len(findings)} potential integer overflow locations")
        return findings


def example_buffer_overflow_detection(binary_path: str):
    """
    Example: Detect buffer overflow vulnerabilities.

    Args:
        binary_path: Path to binary to analyze
    """
    print("\n" + "="*80)
    print("EXAMPLE 1: Buffer Overflow Detection")
    print("="*80 + "\n")

    detector = VulnerabilityDetector(binary_path)
    has_vuln = detector.detect_buffer_overflow_simple()

    if has_vuln:
        print("\n⚠️  POTENTIAL VULNERABILITY FOUND!")
        print("Recommendation: Further analysis required")
    else:
        print("\n✓ No obvious buffer overflow detected in initial scan")


def example_format_string_detection(binary_path: str):
    """
    Example: Detect format string vulnerabilities.

    Args:
        binary_path: Path to binary to analyze
    """
    print("\n" + "="*80)
    print("EXAMPLE 2: Format String Vulnerability Detection")
    print("="*80 + "\n")

    detector = VulnerabilityDetector(binary_path)
    vulns = detector.detect_format_string_vuln()

    if vulns:
        print(f"Found {len(vulns)} potential format string vulnerabilities:")
        for addr in vulns[:10]:  # Show first 10
            print(f"  - Address: {hex(addr)}")
    else:
        print("✓ No format string vulnerabilities detected")


def example_dangerous_functions(binary_path: str):
    """
    Example: Find dangerous function calls.

    Args:
        binary_path: Path to binary to analyze
    """
    print("\n" + "="*80)
    print("EXAMPLE 3: Dangerous Function Detection")
    print("="*80 + "\n")

    detector = VulnerabilityDetector(binary_path)

    print("Searching for dangerous string functions...")
    strcpy_addrs = detector.detect_dangerous_strcpy()

    print("\nSearching for user input sources...")
    input_addrs = detector.find_user_input_sources()

    print("\nAnalyzing memory operations...")
    detector.analyze_memory_operations()


def example_integer_overflow(binary_path: str):
    """
    Example: Check for integer overflow vulnerabilities.

    Args:
        binary_path: Path to binary to analyze
    """
    print("\n" + "="*80)
    print("EXAMPLE 4: Integer Overflow Detection")
    print("="*80 + "\n")

    detector = VulnerabilityDetector(binary_path)
    findings = detector.check_integer_overflow()

    if findings:
        print(f"Found {len(findings)} arithmetic operations to review:")
        for finding in findings[:5]:  # Show first 5
            print(f"  - {finding['operation']} at {finding['addr']} in {finding['function']}")
    else:
        print("✓ No obvious integer overflow candidates found")


def example_complete_analysis(binary_path: str):
    """
    Example: Perform a complete vulnerability analysis.

    Args:
        binary_path: Path to binary to analyze
    """
    print("\n" + "="*80)
    print("COMPLETE VULNERABILITY ANALYSIS")
    print("="*80 + "\n")
    print(f"Analyzing: {binary_path}\n")

    detector = VulnerabilityDetector(binary_path)

    # 1. Basic information
    print("[1/5] Binary Information")
    print(f"  Architecture: {detector.project.arch}")
    print(f"  Entry point: {hex(detector.project.entry)}")
    print(f"  Binary base: {hex(detector.project.loader.main_object.mapped_base)}")

    # 2. Find dangerous functions
    print("\n[2/5] Dangerous Function Analysis")
    detector.detect_dangerous_strcpy()

    # 3. Find input sources
    print("\n[3/5] User Input Analysis")
    detector.find_user_input_sources()

    # 4. Memory operations
    print("\n[4/5] Memory Operation Analysis")
    detector.analyze_memory_operations()

    # 5. Integer overflow check
    print("\n[5/5] Integer Overflow Check")
    detector.check_integer_overflow()

    print("\n" + "="*80)
    print("Analysis complete!")
    print("="*80)


def main():
    """Main function demonstrating all examples."""
    import sys

    if len(sys.argv) < 2:
        print("Usage: python3 macos_vuln_examples.py <binary_path> [example_number]")
        print("\nExamples:")
        print("  1 - Buffer overflow detection")
        print("  2 - Format string vulnerability detection")
        print("  3 - Dangerous function detection")
        print("  4 - Integer overflow detection")
        print("  5 - Complete analysis (all of the above)")
        print("\nDefault: Run complete analysis")
        sys.exit(1)

    binary_path = sys.argv[1]
    example = sys.argv[2] if len(sys.argv) > 2 else "5"

    examples = {
        "1": example_buffer_overflow_detection,
        "2": example_format_string_detection,
        "3": example_dangerous_functions,
        "4": example_integer_overflow,
        "5": example_complete_analysis
    }

    if example in examples:
        examples[example](binary_path)
    else:
        print(f"Unknown example: {example}")
        print("Valid examples: 1, 2, 3, 4, 5")
        sys.exit(1)


if __name__ == '__main__':
    main()
