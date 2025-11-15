import os
import subprocess
import google.genai.types as types


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="run python file in the specified directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The python file path to run with code",
            ),
             "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the Python file.",
                ),
                description="Optional arguments to pass to the Python file.",
            ),
        },
        required=["file_path"]
    ),
)

def run_python_file(working_directory, file_path, args=None):
    absolute_path_file = os.path.abspath(os.path.join(working_directory, file_path))
    absolute_path_working_directory = os.path.abspath(working_directory)
    try :
        if not absolute_path_file.startswith(absolute_path_working_directory):
         return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if(not os.path.exists(absolute_path_file)):
         return f'Error: File "{file_path}" not found.'
        if(not absolute_path_file.endswith(".py")):
         return f'Error: "{file_path}" is not a Python file.'
    
        completed_process= subprocess.run(["python", absolute_path_file, *args], timeout=30, cwd=absolute_path_working_directory  , capture_output=True, text=True)
        if(completed_process.stdout.strip()=="" and completed_process.stderr.strip()==""):
            return "No output produced."
        if(completed_process.returncode != 0):
           return f'STDOUT:"{completed_process.stdout}", STDERR:"{completed_process.stderr}", Process exited with code "{completed_process.returncode}".'
        return f'STDOUT:"{completed_process.stdout}", STDERR:"{completed_process.stderr}".'
    except Exception as e:
        return f"Error: executing Python file: {e}"