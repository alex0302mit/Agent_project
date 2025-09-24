#!/usr/bin/env python3
"""
Test file for the run_python_file function.
"""

import os
import sys

# Add the functions directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'functions'))

from run_python_file import run_python_file

def main():
    # Get the path to calculator directory
    current_dir = os.path.dirname(os.path.abspath(__file__))
    calculator_path = os.path.join(current_dir, "calculator")
    
    # Test 1: Run main.py without arguments (should print usage instructions)
    print('run_python_file("calculator", "main.py"):')
    print("Result:")
    result1 = run_python_file(calculator_path, "main.py")
    print(result1)
    print()
    print("-" * 50)
    print()
    
    # Test 2: Run main.py with calculator expression
    print('run_python_file("calculator", "main.py", ["3 + 5"]):')
    print("Result:")
    result2 = run_python_file(calculator_path, "main.py", ["3 + 5"])
    print(result2)
    print()
    print("-" * 50)
    print()
    
    # Test 3: Run tests.py
    print('run_python_file("calculator", "tests.py"):')
    print("Result:")
    result3 = run_python_file(calculator_path, "tests.py")
    print(result3)
    print()
    print("-" * 50)
    print()
    
    # Test 4: Try to run ../main.py (should fail - outside working directory)
    print('run_python_file("calculator", "../main.py"):')
    print("Result:")
    result4 = run_python_file(calculator_path, "../main.py")
    print(result4)
    print()
    print("-" * 50)
    print()
    
    # Test 5: Try to run nonexistent.py (should fail - file not found)
    print('run_python_file("calculator", "nonexistent.py"):')
    print("Result:")
    result5 = run_python_file(calculator_path, "nonexistent.py")
    print(result5)

if __name__ == "__main__":
    main()
