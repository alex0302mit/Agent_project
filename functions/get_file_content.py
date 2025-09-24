import os
from config import MAX_FILE_SIZE  # We'll create this


def get_file_content(working_directory, file_path):
    # 1. Validate path is within working directory
    try:
        # Resolve absolute paths
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
        
        # Check if file is within working directory
        if not abs_file_path.startswith(abs_working_dir + os.sep) and abs_file_path != abs_working_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    # 2. Check if file exists and is regular file
    # Read file contents
        with open(abs_file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Truncate if necessary
        if len(content) > MAX_FILE_SIZE:
            content = content[:MAX_FILE_SIZE] + f'[...File "{file_path}" truncated at {MAX_FILE_SIZE} characters]'
        
        return content
        
    except Exception as e:
        return f"Error: {str(e)}"
    # 3. Read file contents
    # 4. Handle truncation if needed
    # 5. Handle any exceptions