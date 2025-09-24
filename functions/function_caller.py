import os
from google.genai import types

# Import the actual functions
from get_files_info import get_files_info
from get_file_content import get_file_content
from run_python_file import run_python_file
from write_file import write_file

# Dictionary mapping function names to actual functions
FUNCTION_MAP = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "run_python_file": run_python_file,
    "write_file": write_file
}

def call_function(function_call_part, verbose=False):
    """
    Handle the abstract task of calling one of our four functions.
    
    Args:
        function_call_part: types.FunctionCall with .name and .args properties
        verbose: If True, print detailed function call information
        
    Returns:
        types.Content with function response
    """
    function_name = function_call_part.name
    function_args = dict(function_call_part.args)  # Convert to regular dict
    
    # Print function call information
    if verbose:
        print(f"Calling function: {function_name}({function_args})")
    else:
        print(f" - Calling function: {function_name}")
    
    # Check if function exists
    if function_name not in FUNCTION_MAP:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    
    # Add working directory to arguments - use project root instead of calculator
    # Get the directory where this script is located (functions directory)
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # Go up one level to get to the project root
    project_root = os.path.dirname(current_dir)
    function_args["working_directory"] = project_root
    
    try:
        # Call the actual function
        function_result = FUNCTION_MAP[function_name](**function_args)
        
        # Return success response
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": function_result},
                )
            ],
        )
        
    except Exception as e:
        # Return error response
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Function execution failed: {str(e)}"},
                )
            ],
        )
