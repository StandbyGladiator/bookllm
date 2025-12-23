import os
from google.genai import types

def get_file_content(working_directory, file_path):
    
    MAX_CHARS = 10000
    
    abs_working_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_working_path, file_path))
    # Will be True or False
    valid_target_dir = os.path.commonpath([abs_working_path, target_dir]) == abs_working_path
    #print(abs_working_path, target_dir)
    if not valid_target_dir:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_dir):
        return f'Error: File not found or is not a regular file: "{file_path}"'


    try:
        with open(target_dir, "r") as f:
            
            file_content_string = f.read(MAX_CHARS)
            # After reading the first MAX_CHARS...
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return file_content_string
    
    except Exception as e:
        return f'Error reading file "{file_path}": {e}'

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads a file in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to the file to read from, relative to the working directory (default is the working directory itself)",
            ),
            
        },
    ),
)