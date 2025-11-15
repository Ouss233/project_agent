import os
import google.genai.types as types


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="write in file in the specified directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file where the content will be written, relative to the working directory.",
            ),
             "content": types.Schema(
                type=types.Type.STRING,
                description="the content to write into the file.",
            ),
        },
        required=["file_path","content"]
    ),
)


def write_file(working_directory, file_path, content):
     try :
        absolute_path_file = os.path.abspath(os.path.join(working_directory, file_path))
        absolute_path_working_directory = os.path.abspath(working_directory)
        #print("absolute_path_directory:",absolute_path_file )
        #print("absolute_path_working_directory:",absolute_path_working_directory )

       
        if not absolute_path_file.startswith(absolute_path_working_directory):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if(not os.path.exists(absolute_path_file)):
            os.makedirs(os.path.dirname(absolute_path_file), exist_ok=True)
        with open(absolute_path_file, "w") as f:
                f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
     except Exception as e:
        return f"Error: {e}"
    