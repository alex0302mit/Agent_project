import os

def get_files_info(working_directory, directory="."):
    """
    List files and directories with detailed information in a formatted string.
    
    Args:
        working_directory: The base directory that serves as the security boundary
        directory: Relative path within working_directory (defaults to current directory)
    
    Returns:
        Formatted string with file information or error message string if any issues occur
    """
    try:
        # Create the full path by joining working_directory with the relative directory
        full_path = os.path.join(working_directory, directory)
        
        # Resolve any relative path components (like ../ or ./) to get absolute path
        absolute_path = os.path.abspath(full_path)
        absolute_working_dir = os.path.abspath(working_directory)
        
    except Exception as e:
        return f'Error: Failed to process paths: {str(e)}'
    
    # Validate that the absolute path stays within the working directory boundaries
    # Use os.path.commonpath to check if they share the same root
    try:
        common_path = os.path.commonpath([absolute_path, absolute_working_dir])
        if common_path != absolute_working_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    except ValueError:
        # This happens when paths are on different drives (Windows) or completely different roots
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    except Exception as e:
        return f'Error: Failed to validate directory boundaries: {str(e)}'
    
    # Additional check: ensure the resolved path starts with working directory
    try:
        if not absolute_path.startswith(absolute_working_dir + os.sep) and absolute_path != absolute_working_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    except Exception as e:
        return f'Error: Failed to validate path boundaries: {str(e)}'
    
    # Check if the directory exists
    try:
        if not os.path.exists(absolute_path):
            return f'Error: Directory "{directory}" does not exist'
    except Exception as e:
        return f'Error: Failed to check if directory exists: {str(e)}'
    
    # Check if it's actually a directory
    try:
        if not os.path.isdir(absolute_path):
            return f'Error: "{directory}" is not a directory'
    except Exception as e:
        return f'Error: Failed to check if path is directory: {str(e)}'
    
    # Build formatted string with file and directory information
    try:
        items_info = []
        
        # List directory contents
        items = os.listdir(absolute_path)
        
        for item in items:
            try:
                item_path = os.path.join(absolute_path, item)
                
                # Get file size and directory status
                file_size = os.path.getsize(item_path)
                is_dir = os.path.isdir(item_path)
                
                # Format the line according to specification
                line = f"- {item}: file_size={file_size} bytes, is_dir={is_dir}"
                items_info.append(line)
                
            except OSError as e:
                # Handle issues with individual files (broken symlinks, permission issues, etc.)
                return f'Error: Failed to get information for "{item}": {str(e)}'
            except Exception as e:
                return f'Error: Unexpected error processing "{item}": {str(e)}'
        
        # Join all lines with newlines to create the final string
        return "\n".join(items_info)
        
    except PermissionError:
        return f'Error: Permission denied accessing "{directory}"'
    except FileNotFoundError:
        return f'Error: Directory "{directory}" not found'
    except NotADirectoryError:
        return f'Error: "{directory}" is not a directory'
    except OSError as e:
        return f'Error: System error accessing "{directory}": {str(e)}'
    except Exception as e:
        return f'Error: Unexpected error listing directory "{directory}": {str(e)}'