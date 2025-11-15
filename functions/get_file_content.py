import os
from config import MAX_CHARS
import google.genai.types as types




schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="List the content of a file in the specified directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
             "file_path": types.Schema(
                type=types.Type.STRING,
                description="the file path from which the content is displayed.",
            ),
            
        },
        required=["file_path"]
    ),
)

def get_file_content(working_directory, file_path):
     try :
        absolute_path_directory = os.path.abspath(os.path.join(working_directory, file_path))
        absolute_path_working_directory = os.path.abspath(working_directory)
        #print("absolute_path_directory:",absolute_path_directory )
        #print("absolute_path_working_directory:",absolute_path_working_directory )

       
        if not absolute_path_directory.startswith(absolute_path_working_directory):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if(not os.path.isfile(absolute_path_directory)):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        

        with open(absolute_path_directory, "r") as f:
            file_content_string = f.read()
            if(len(file_content_string) > 1000):
                return file_content_string[:MAX_CHARS] + f'[...File "{file_path}" truncated at 10000 characters]'
            else :
                return file_content_string

     
     except Exception as e:
        return f"Error: {e}"