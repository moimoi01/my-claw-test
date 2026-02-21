# CLI Calculator

A simple command-line calculator written in Python. Supports basic arithmetic operations: addition, subtraction, multiplication, division, and exponentiation.

## Installation

No external dependencies required. Just Python 3.6+.

```bash
git clone https://github.com/moimoi01/my-claw-test.git
cd my-claw-test
chmod +x calculator.py
```

## Usage

```bash
./calculator.py <operation> <number1> <number2>
```

### Operations

- **add** - Add two numbers
- **subtract** - Subtract two numbers
- **multiply** - Multiply two numbers
- **divide** - Divide two numbers (raises error on division by zero)
- **power** - Raise first number to the power of second number

## Examples

```bash
# Addition
./calculator.py add 5 3
# Output: 5.0 add 3.0 = 8.0

# Subtraction
./calculator.py subtract 10 7
# Output: 10.0 subtract 7.0 = 3.0

# Multiplication
./calculator.py multiply 6 4
# Output: 6.0 multiply 4.0 = 24.0

# Division
./calculator.py divide 20 4
# Output: 20.0 divide 4.0 = 5.0

# Power
./calculator.py power 2 8
# Output: 2.0 power 8.0 = 256.0
```

## Error Handling

The calculator handles division by zero gracefully:

```bash
./calculator.py divide 10 0
# Error: Cannot divide by zero
```

## License

MIT
