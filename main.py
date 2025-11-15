
import os
import sys
from dotenv import load_dotenv
from google.genai import types
from google import genai
from functions.get_files_info import *
from call_function import available_functions, call_function

def main():
    if(len(sys.argv) < 2):
        print("input text missing")
        sys.exit(1)
    else:
        system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""
        messages = [types.Content(role="user", parts=[types.Part(text=sys.argv[1])]),]
        print("Hello from project-agent!")
        load_dotenv()
        api_key = os.environ.get("GEMINI_API_KEY")
        client = genai.Client(api_key=api_key)
        
        for i in range(20):
            try:
                response = client.models.generate_content(model='gemini-2.0-flash-001', contents=messages, config=types.GenerateContentConfig(tools=[available_functions],system_instruction=system_prompt))
                for candidate in response.candidates:
                    messages.append(candidate.content)
                if(response.function_calls ==None):
                    if(response.text):
                        print(response.text)
                        break
                else:
                    for function_call_part in response.function_calls:
                        function_call_result = call_function(function_call_part, "--verbose" in sys.argv)
                        function_call_response = function_call_result.parts[0].function_response.response.get('result')
                        if (function_call_response == None):
                            raise Exception("Exception raised")
                        elif ("--verbose" in sys.argv):
                            print(f"-> {function_call_response}")
                        #print("****",function_call_response)        
                        function_call_result_content = types.Content(
                            role="user",
                            parts=[types.Part(text=function_call_response)]
                        )
                        messages.append(function_call_result_content)
            except Exception as exception:
                print(f"An error has occupred exception{exception}")




        
        if("--verbose" in sys.argv):
            print("User prompt:",sys.argv[1])
            print("Prompt tokens:",response.usage_metadata.prompt_token_count)
            print("Response tokens:",response.usage_metadata.candidates_token_count)


 
if __name__ == "__main__":
    main()

#contents='Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.'