#!/usr/bin/env python3
"""
Welcome script for SWE-PolyBench
"""

def main():
    """Display a welcome message for SWE-PolyBench"""
    welcome_message = """
    ╔══════════════════════════════════════════════════════════════════╗
    ║                                                                  ║
    ║          Welcome to SWE-PolyBench!                              ║
    ║                                                                  ║
    ║  A multi-language benchmark for repository level evaluation     ║
    ║  of coding agents                                                ║
    ║                                                                  ║
    ║  Supported Languages: Java, JavaScript, TypeScript, Python       ║
    ║  Total Instances: 2110 (500 in sampled dataset)                 ║
    ║                                                                  ║
    ║  For more information, visit:                                    ║
    ║  https://amazon-science.github.io/SWE-PolyBench/                ║
    ║                                                                  ║
    ╚══════════════════════════════════════════════════════════════════╝
    """
    print(welcome_message)

if __name__ == "__main__":
    main()
