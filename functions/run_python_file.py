import os
import subprocess
import sys

def run_python_file(working_directory, file_path, args=[]):
    """
    Execute a Python file within the working directory with security validation.
    
    Args:
        working_directory: The base directory that serves as the security boundary
        file_path: Relative path within working_directory to the Python file to execute
        args: List of command line arguments to pass to the Python script
    
    Returns:
        Formatted output string or error message string if any issues occur
    """
    try:
        # Create the full path by joining working_directory with the relative file_path
        full_path = os.path.join(working_directory, file_path)
        
        # Resolve any relative path components (like ../ or ./) to get absolute path
        absolute_path = os.path.abspath(full_path)
        absolute_working_dir = os.path.abspath(working_directory)
        
        # Validate that the absolute path stays within the working directory boundaries
        common_path = os.path.commonpath([absolute_path, absolute_working_dir])
        if common_path != absolute_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        # Additional check: ensure the resolved path starts with working directory
        if not absolute_path.startswith(absolute_working_dir + os.sep) and absolute_path != absolute_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        # Check if the file exists
        if not os.path.exists(absolute_path):
            return f'Error: File "{file_path}" not found.'
        
        # Check if it's a Python file
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file.'
        
        # Execute the Python file
        cmd = [sys.executable, absolute_path] + args
        
        completed_process = subprocess.run(
            cmd,
            cwd=working_directory,  # Set working directory
            capture_output=True,
            text=True,
            timeout=30  # 30 second timeout
        )
        
        # Format the output
        output_parts = []
        
        # Add STDOUT if present
        if completed_process.stdout:
            output_parts.append(f"STDOUT:\n{completed_process.stdout.rstrip()}")
        
        # Add STDERR if present
        if completed_process.stderr:
            output_parts.append(f"STDERR:\n{completed_process.stderr.rstrip()}")
        
        # Check for non-zero exit code
        if completed_process.returncode != 0:
            output_parts.append(f"Process exited with code {completed_process.returncode}")
        
        # Return formatted output or "No output produced."
        if output_parts:
            return "\n".join(output_parts)
        else:
            return "No output produced."
            
    except subprocess.TimeoutExpired:
        return f"Error: executing Python file: Process timed out after 30 seconds"
    except Exception as e:
        return f"Error: executing Python file: {e}"