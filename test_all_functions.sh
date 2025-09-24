#!/bin/bash
# Create this as test_all_functions.sh

echo "=== Testing AI Agent Function Calls ==="
echo

echo "1. Testing directory listing:"
uv run main.py "list the directory contents" --verbose
echo

echo "2. Testing file reading:"
uv run main.py "show me the contents of functions/config.py" --verbose
echo

echo "3. Testing file writing:"
uv run main.py "create a file called test_agent.txt with content 'This file was created by the AI agent!'" --verbose
echo

echo "4. Testing Python execution:"
uv run main.py "run the calculator tests" --verbose
echo

echo "5. Testing calculator execution:"
uv run main.py "execute calculator/main.py with argument '2 * 3 + 1'" --verbose
echo

echo "=== All tests completed ==="