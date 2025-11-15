import os
from functions.get_file_content import *
from functions.run_python_file import *
from functions.write_file import *
import google.genai.types as types




schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)



def get_files_info(working_directory, directory="."):
    try :
        absolute_path_directory = os.path.abspath(os.path.join(working_directory, directory))
        absolute_path_working_directory = os.path.abspath(working_directory)
        #print(f'absolute_path_directory :{absolute_path_directory} ')
        #print(f'absolute_path_working_directory :{absolute_path_working_directory} ')
        #joined_path = os.path.join(absolute_path, directory)
        if not absolute_path_directory.startswith(absolute_path_working_directory):
            return f'Result for \'{directory}\' directory:\nError: Cannot list "{directory}" as it is outside the permitted working directory'
       # print(f'Working dir: {working_directory}')
       # print(f'Directory: {directory}')
        #print(f'Joined path: {joined_path}')
       # print(f'Abs path: {absolute_path}')
        #if (not os.path.isfile(absolute_path_directory) and not os.path.isdir(absolute_path_directory)):
            #return f'Result for \'{directory}\' directory:\nError: Cannot list "{directory}" as it is outside the permitted working directory'
        if(not os.path.isdir(absolute_path_directory)):
            return f'Result for \'{directory}\' directory:\nError: "{directory}" is not a directory'

        elements = os.listdir(absolute_path_directory)

        if directory == "." :
            result = f'Result for current directory:\n'
        else :
            result = f'Result for \'{directory}\' directory:\n'
        
        for element in elements:
            result +=  f'- {element}: file_size={os.path.getsize(os.path.join(absolute_path_directory, element))} bytes, is_dir={os.path.isdir(os.path.join(absolute_path_directory, element))}\n'
        return result
    except Exception as e:
        return f"Error: {e}"
