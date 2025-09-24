import os

def write_file(working_directory, file_path, content):
    """
    Write content to a file within the working directory with security validation.
    
    Args:
        working_directory: The base directory that serves as the security boundary
        file_path: Relative path within working_directory where to write the file
        content: Content to write to the file
    
    Returns:
        Success message string or error message string if any issues occur
    """
    try:
        # Create the full path by joining working_directory with the relative file_path
        full_path = os.path.join(working_directory, file_path)
        
        # Resolve any relative path components (like ../ or ./) to get absolute path
        absolute_path = os.path.abspath(full_path)
        absolute_working_dir = os.path.abspath(working_directory)
        
    except Exception as e:
        return f'Error: Failed to process paths: {str(e)}'
    
    # Validate that the absolute path stays within the working directory boundaries
    try:
        common_path = os.path.commonpath([absolute_path, absolute_working_dir])
        if common_path != absolute_working_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    except ValueError:
        # This happens when paths are on different drives (Windows) or completely different roots
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    except Exception as e:
        return f'Error: Failed to validate directory boundaries: {str(e)}'
    
    # Additional check: ensure the resolved path starts with working directory
    try:
        if not absolute_path.startswith(absolute_working_dir + os.sep) and absolute_path != absolute_working_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    except Exception as e:
        return f'Error: Failed to validate path boundaries: {str(e)}'
    
    # Create parent directories if they don't exist
    try:
        parent_dir = os.path.dirname(absolute_path)
        if parent_dir and not os.path.exists(parent_dir):
            os.makedirs(parent_dir, exist_ok=True)
    except Exception as e:
        return f'Error: Failed to create parent directories: {str(e)}'
    
    # Write the content to the file
    try:
        with open(absolute_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        # Return success message with character count
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
    except PermissionError:
        return f'Error: Permission denied writing to "{file_path}"'
    except OSError as e:
        return f'Error: System error writing to "{file_path}": {str(e)}'
    except Exception as e:
        return f'Error: Unexpected error writing to "{file_path}": {str(e)}'
