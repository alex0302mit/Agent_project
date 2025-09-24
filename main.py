import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Add the functions directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'functions'))

# Import the function caller
from function_caller import call_function

# Load environment variables first
load_dotenv()
# Get API key from environment variable
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

# Define available functions for the LLM
available_functions = types.Tool(
    function_declarations=[
        types.FunctionDeclaration(
            name="get_files_info",
            description="List files and directories with detailed information",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "directory": types.Schema(
                        type=types.Type.STRING,
                        description="Relative path to directory to list (default: '.')"
                    )
                },
                required=["directory"]
            )
        ),
        types.FunctionDeclaration(
            name="get_file_content",
            description="Read and return the contents of a file",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "file_path": types.Schema(
                        type=types.Type.STRING,
                        description="Relative path to the file to read"
                    )
                },
                required=["file_path"]
            )
        ),
        types.FunctionDeclaration(
            name="run_python_file",
            description="Execute a Python file and return its output",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "file_path": types.Schema(
                        type=types.Type.STRING,
                        description="Relative path to the Python file to execute"
                    ),
                    "args": types.Schema(
                        type=types.Type.ARRAY,
                        description="Optional command line arguments to pass to the Python script",
                        items=types.Schema(type=types.Type.STRING)
                    )
                },
                required=["file_path"]
            )
        ),
        types.FunctionDeclaration(
            name="write_file",
            description="Write content to a file, creating it if it doesn't exist",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "file_path": types.Schema(
                        type=types.Type.STRING,
                        description="Relative path to the file to write to"
                    ),
                    "content": types.Schema(
                        type=types.Type.STRING,
                        description="Content to write to the file"
                    )
                },
                required=["file_path", "content"]
            )
        )
    ]
)

def generate_content(messages, verbose=False):
    """
    Handle the conversation loop with the LLM, including function calls.
    This implements the feedback loop required by the assignment.
    """
    MAX_ITERATIONS = 20
    
    for iteration in range(MAX_ITERATIONS):
        try:
            if verbose:
                print(f"\n--- Iteration {iteration + 1} ---")
            
            # Generate content using the ENTIRE conversation history
            response = client.models.generate_content(
                model="gemini-2.0-flash-001",
                contents=messages,  # Pass the complete conversation history
                config=types.GenerateContentConfig(
                    tools=[available_functions], 
                    system_instruction="""
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents  
- Execute Python files with optional arguments
- Write or overwrite files


All paths you provide should be relative to the project root directory. For example:
- Use "calculator/main.py" to access the calculator's main file
- Use "functions/config.py" to access configuration files
- Use "calculator/tests.py" to run the calculator tests
- Use "." to list the project root directory
- Use "calculator" to list the calculator directory
You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.

After you've gathered the information you need through function calls, provide a clear and helpful final response to the user's question.
"""
                ),
            )
            
            # Add the LLM's response to the conversation
            # This is crucial - we need to preserve the entire conversation context
            for candidate in response.candidates:
                messages.append(candidate.content)
            
            # Check if we have function calls to execute
            function_calls_found = False
            function_responses = []
            
            # Process all function calls in this response
            for candidate in response.candidates:
                for part in candidate.content.parts:
                    if hasattr(part, 'function_call') and part.function_call:
                        function_calls_found = True
                        
                        # Execute the function call
                        function_result = call_function(part.function_call, verbose=verbose)
                        function_responses.append(function_result)
            
            # If we had function calls, add their results to the conversation
            if function_calls_found:
                # Convert function responses to the format expected by the LLM
                for function_response in function_responses:
                    messages.append(function_response)
                
                # Continue to next iteration to let LLM process the function results
                continue
            
            # If no function calls were made, check if we have a final text response
            if hasattr(response, 'text') and response.text:
                print("Final response:")
                print(response.text)
                return  # Successfully completed
            
            # If we get here, something unexpected happened
            if verbose:
                print("Warning: No function calls and no text response")
                
        except Exception as e:
            print(f"Error during generation: {e}")
            if verbose:
                import traceback
                traceback.print_exc()
            return
    
    # If we've reached max iterations without a final answer
    print(f"Warning: Reached maximum iterations ({MAX_ITERATIONS}) without a final response.")

def main():
    # Check if a prompt was provided as command line argument
    if len(sys.argv) < 2:
        print("Usage: python main.py [--verbose] \"Your prompt here\"")
        print("Usage: python main.py \"Your prompt here\"")
        print("Example: uv run main.py \"What files are in the root?\"")
        exit(1)
    
    # Check for --verbose flag
    verbose = False
    user_prompt = ""
    
    # Get the prompt (always the first argument after script name)
    user_prompt = sys.argv[1]
    
    # Check for --verbose flag (should be after the prompt)
    verbose = len(sys.argv) > 2 and sys.argv[2] == "--verbose"

    # Initialize the conversation with the user's prompt
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
   
    # Start the conversation loop
    generate_content(messages, verbose=verbose)

if __name__ == "__main__":
    main()
