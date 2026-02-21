#!/usr/bin/env python3
"""
Simple CLI Calculator
A command-line calculator supporting basic arithmetic operations.
"""

import sys
import argparse
from typing import Union


def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Subtract two numbers."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


def divide(a: float, b: float) -> float:
    """Divide two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(a: float, b: float) -> float:
    """Raise a to the power of b."""
    return a ** b


def main():
    parser = argparse.ArgumentParser(
        description="A simple CLI calculator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  calculator.py add 5 3
  calculator.py multiply 10 2
  calculator.py divide 100 4
  calculator.py power 2 8
        """
    )
    
    parser.add_argument(
        'operation',
        choices=['add', 'subtract', 'multiply', 'divide', 'power'],
        help='Operation to perform'
    )
    parser.add_argument('a', type=float, help='First number')
    parser.add_argument('b', type=float, help='Second number')
    
    args = parser.parse_args()
    
    operations = {
        'add': add,
        'subtract': subtract,
        'multiply': multiply,
        'divide': divide,
        'power': power,
    }
    
    try:
        result = operations[args.operation](args.a, args.b)
        print(f"{args.a} {args.operation} {args.b} = {result}")
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
