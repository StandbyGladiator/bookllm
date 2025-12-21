import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
    abs_working_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_working_path, file_path))
    # Will be True or False
    valid_target_dir = os.path.commonpath([abs_working_path, target_dir]) == abs_working_path
    #print(abs_working_path, target_dir)
    if not valid_target_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(target_dir):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    
    if file_path[-3:] != ".py":
        return f'Error: "{file_path}" is not a Python file'

    command = ["python", target_dir]
    if args != None:
        command.extend(args)

    result = subprocess.run(command, capture_output=True, cwd=os.path.dirname(target_dir), text=True,timeout=30)
    return_string = ""
    if result.returncode > 0:
        return_string += f"Process exited with code {result.returncode}\n"
    if result.stdout == "" and result.stderr == "":
        return_string += "No output produced\n"
    else:
        return_string += f"STDOUT: {result.stdout}\nSTDERR:{result.stderr}"
    
    return return_string