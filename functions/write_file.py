import os

def write_file(working_directory, file_path, content):
    abs_working_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_working_path, file_path))
    # Will be True or False
    valid_target_dir = os.path.commonpath([abs_working_path, target_dir]) == abs_working_path
    if not valid_target_dir:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(target_dir):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    os.makedirs(os.path.dirname(target_dir), exist_ok=True)

    try:
        with open(target_dir, "w") as f:
            
            f.write(content)
            
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except Exception as e:
        return f'Error reading file "{file_path}": {e}'