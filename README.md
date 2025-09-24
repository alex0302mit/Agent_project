# AI Agent Project

This is an AI-powered coding agent built with Google's Gemini API that can perform various file operations and code execution tasks using natural language commands.

## Features

- **File Operations**: List directories, read file contents, write files
- **Code Execution**: Run Python scripts with arguments
- **Natural Language Interface**: Interact with the agent using natural language prompts
- **Security**: All operations are constrained to the working directory for security
- **Function Calling**: Uses Gemini's function calling capabilities for structured responses
- **Error Handling**: Comprehensive error handling with retry logic for API failures

## Functions

- `get_files_info()` - List files and directories with detailed information (size, type)
- `get_file_content()` - Read and return file contents with truncation support
- `run_python_file()` - Execute Python files with optional arguments and capture output
- `write_file()` - Create or overwrite files with specified content

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/alex0302mit/Agent_project.git
   cd Agent_project
   ```

2. Install dependencies using UV:
   ```bash
   uv install
   ```

3. Create a `.env` file with your Gemini API key:
   ```bash
   echo "GEMINI_API_KEY=your_api_key_here" > .env
   ```

4. Run the agent:
   ```bash
   uv run main.py "your prompt here"
   ```

## Usage Examples

```bash
# List files in directory
uv run main.py "what files are in the root directory?"

# Read a file
uv run main.py "show me the contents of main.py"

# Create a file
uv run main.py "create a hello.txt file with 'Hello World'"

# Run Python code
uv run main.py "execute the calculator tests"

# Run calculator with arguments
uv run main.py "run calculator/main.py with expression '2 + 3 * 4'"

# Use verbose mode for detailed output
uv run main.py "list files" --verbose
```

## Project Structure

```
agent_project/
├── main.py                 # Main application entry point
├── functions/              # Function implementations
│   ├── get_files_info.py   # Directory listing with security validation
│   ├── get_file_content.py # File reading with truncation
│   ├── write_file.py       # File writing with path validation
│   ├── run_python_file.py  # Python execution with output capture
│   ├── function_caller.py  # Function dispatch and error handling
│   └── config.py          # Configuration constants
├── calculator/             # Example calculator application
│   ├── main.py            # Calculator CLI interface
│   ├── tests.py           # Unit tests
│   ├── lorem.txt          # Test file
│   └── pkg/               # Calculator package
│       ├── calculator.py  # Calculator logic
│       └── render.py      # Output formatting
├── tests.py               # Agent function tests
├── test_all_functions.sh  # Comprehensive test script
└── .env.example          # Environment variable template
```

## Technologies Used

- **Python 3.9+**: Core programming language
- **Google Gemini API**: AI model for natural language processing and function calling
- **UV Package Manager**: Fast Python package and project manager
- **Function Calling**: Structured AI responses with parameter validation
- **Security Constraints**: Path validation and working directory restrictions

## Security Features

- **Path Validation**: All file operations are restricted to the working directory
- **Directory Traversal Protection**: Prevents access to files outside the project
- **API Key Protection**: Environment variables for secure credential storage
- **Input Sanitization**: Proper handling of user inputs and file paths

## API Error Handling

The agent includes robust error handling for API issues:

- **Retry Logic**: Automatic retries with exponential backoff for temporary failures
- **Rate Limiting**: Handles API rate limits gracefully
- **Timeout Protection**: Prevents hanging on long-running operations
- **Graceful Degradation**: Informative error messages for users

## Example Calculator

The project includes a fully functional calculator application demonstrating:

- Expression parsing and evaluation
- JSON output formatting
- Comprehensive unit tests
- Command-line interface

## Development

To run tests:
```bash
# Test individual functions
uv run tests.py

# Test all functionality
./test_all_functions.sh

# Run calculator tests
uv run main.py "execute calculator/tests.py"
```

## Contributing

This project demonstrates AI agent capabilities for:
- Code analysis and file manipulation
- Automated task execution
- Natural language command processing
- Secure file system operations

Built as part of the Boot.dev curriculum for learning AI agent development patterns.

## License

This project is for educational purposes as part of the Boot.dev AI agent course.
