import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    abs_working_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_working_path, directory))
    # Will be True or False
    valid_target_dir = os.path.commonpath([abs_working_path, target_dir]) == abs_working_path
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    try:
        files_info = []
        dir_list = os.listdir(target_dir)   
        for item in dir_list:
            filepath = os.path.join(target_dir, item)
            file_size = 0
            is_dir = os.path.isdir(filepath)
            file_size = os.path.getsize(filepath)
            files_info.append(f"- {item}: file_size={file_size} bytes, is_dir={is_dir}")
        
        return "\n".join(files_info)
    except Exception as e:
        return f"Error: List file error {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)