import sys

if len(sys.argv) != 2:
    print("Usage: python celsius_to_fahrenheit.py <celsius>")
    sys.exit(1)

try:
    celsius = float(sys.argv[1])
    fahrenheit = (celsius * 9/5) + 32
    print(f"Temperature in Fahrenheit: {fahrenheit}")
except ValueError:
    print("Please enter a valid numeric value for Celsius")