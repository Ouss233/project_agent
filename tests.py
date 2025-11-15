import unittest
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file
import difflib

def show_diff(text1: str, text2: str):
    diff = difflib.unified_diff(
        text1.splitlines(),
        text2.splitlines(),
        fromfile="String1",
        tofile="String2",
        lineterm=""
    )
    for line in diff:
        print(line)



class TestRunPython(unittest.TestCase):
    def setUp(self):
        #self.getFileInfo = get_files_info(working_directory=any,directory=".")
        #self.getFileContent = get_file_content(working_directory=any,file_path=".")
        #self.writeFile =write_file(working_directory=any, file_path=".", content="")
        self.runPythonFile=run_python_file(working_directory="", file_path=".", args=[])
        self.maxDiff = None

    # def test_get_files_info(self):
    #     result = get_files_info("calculator", ".")
    #     expectedSting = "Result for current directory:\n- tests.py: file_size=1342 bytes, is_dir=False\n- main.py: file_size=575 bytes, is_dir=False\n- pkg: file_size=160 bytes, is_dir=True\n"
    #     print("Result:\n ", result)
    #     print("ExpectedString:\n ", expectedSting)
    #     self.assertEqual(result, expectedSting)


    # def test_get_files_info_2(self):
    #     result = get_files_info("calculator", "pkg")
    #     expectedString = "Result for 'pkg' directory:\n- render.py: file_size=766 bytes, is_dir=False\n- __pycache__: file_size=128 bytes, is_dir=True\n- calculator.py: file_size=1737 bytes, is_dir=False\n"
        
    #     print("Result:\n ", result)
    #     print("ExpectedString:\n ", expectedString)
    #     #self.assertEqual(result,expectedString)
    
    # def test_get_files_info_3(self):
    #     result = get_files_info("calculator", "/bin")        
    #     expectedString = 'Result for \'/bin\' directory:\nError: Cannot list \"/bin\" as it is outside the permitted working directory'
    #     print("Result:\n ", result)
    #     print("ExpectedString:\n ", expectedString)
    #     self.assertEqual(result,expectedString)


    # def test_get_files_info_4(self):
    #     result = get_files_info("calculator", "../")        
    #     expectedString = "Result for '../' directory:\nError: Cannot list \"../\" as it is outside the permitted working directory"
    #     #print("Result:\n ", result)
    #     #print("ExpectedString:\n ", expectedString)
    #     self.assertEqual(result,expectedString)

    #def test_get_file_content_1(self):
    #    result = get_file_content("calculator", "lorem.txt")
    #    print("result: ",result)        
    #     expectedString = "Result for '../' directory:\nError: Cannot list \"../\" as it is outside the permitted working directory"
    #     #print("Result:\n ", result)
    #     #print("ExpectedString:\n ", expectedString)
    #     self.assertEqual(result,expectedString)

#     def test_get_file_content_2(self):
#         result = get_file_content("calculator", "main.py")
#         print("result: ",result)        
#         expectedString ="""# main.py

# import sys
# from pkg.calculator import Calculator
# from pkg.render import render


# def main():
#     calculator = Calculator()
#     if len(sys.argv) <= 1:
#         print("Calculator App")
#         print('Usage: python main.py "<expression>"')
#         print('Example: python main.py "3 + 5"')
#         return

#     expression = " ".join(sys.argv[1:])
#     try:
#         result = calculator.evaluate(expression)
#         to_print = render(expression, result)
#         print(to_print)
#     except Exception as e:
#         print(f"Error: {e}")


# if __name__ == "__main__":
#     main()"""
#         show_diff(result,expectedString)
#         #     #print("ExpectedString:\n ", expectedString)
#         self.assertEqual(result,expectedString)

#     def test_get_file_content_3(self):
#         result = get_file_content("calculator", "pkg/calculator.py")
#         print("Result: ", result)
#         expectedString = """# calculator.py

# class Calculator:
#     def __init__(self):
#         self.operators = {
#             "+": lambda a, b: a + b,
#             "-": lambda a, b: a - b,
#             "*": lambda a, b: a * b,
#             "/": lambda a, b: a / b,
#         }
#         self.precedence = {
#             "+": 1,
#             "-": 1,
#             "*": 2,
#             "/": 2,
#         }

#     def evaluate(self, expression):
#         if not expression or expression.isspace():
#             return None
#         tokens = expression.strip().split()
#         return self._evaluate_infix(tokens)

#     def _evaluate_infix(self, tokens):
#         values = []
#         operators = []

#         for token in tokens:
#             if token in self.operators:
#                 while (
#                     operators
#                     and operators[-1] in self.operators
#                     and self.precedence[operators[-1]] >= self.precedence[token]
#                 ):
#                     self._apply_operator(operators, values)
#                 operators.append(token)
#             else:
#                 try:
#                     values.append(float(token))
#                 except ValueError:
#                     raise ValueError(f"invalid token: {token}")

#         while operators:
#             self._apply_operator(operators, values)

#         if len(values) != 1:
#             raise ValueError("invalid expression")

#         return values[0]

#     def _apply_operator(self, operators, values):
#         if not operators:
#             return

#         operator = operators.pop()
#         if len(values) < 2:
#             raise ValueError(f"not enough operands for operator {operator}")

#         b = values.pop()
#         a = values.pop()
#         values.append(self.operators[operator](a, b))[...File "pkg/calculator.py" truncated at 10000 characters]"""
#         #print("Result: ", len(result))
#         print("ExpectedString: ", len(expectedString))
#         #show_diff(result, expectedString)
#         self.assertEqual(result,expectedString)

    # def test_get_file_content_4(self):
    #     result = get_file_content("calculator", "/bin/cat")
    #  #   print("result: ",result)        
    #     expectedString = f"Error: Cannot read \"/bin/cat\" as it is outside the permitted working directory"
    #     self.assertEqual(result,expectedString)

    # def test_get_file_content_1(self):
    #     result = get_file_content("calculator", "pkg/does_not_exist.py")
    #     # print("result: ",result)        
    #     expectedString = f'Error: File not found or is not a regular file: \"pkg/does_not_exist.py\"'
    #     self.assertEqual(result,expectedString)

    #def test_write_file_1(self):
    #    result = write_file("calculator","lorem.txt", "wait, this isn't lorem ipsum")
    #    print("result: ",result)        
    #    expectedString = f'Successfully wrote to "lorem.txt" (28 characters written)'
    #    self.assertEqual(result,expectedString)
    
    #def test_write_file_2(self):
    #     result = write_file("calculator","pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    #     print("result: ",result)        
    #     expectedString = f'Successfully wrote to "pkg/morelorem.txt" (26 characters written)'
    #     self.assertEqual(result,expectedString)
    
    #def test_write_file_3(self):
    #     result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    #     print("result: ",result)        
    #     expectedString = f'Error: Cannot write to \"/tmp/temp.txt\" as it is outside the permitted working directory'
    #     self.assertEqual(result,expectedString)

    def test_run_python_file_1(self):
        result = run_python_file("calculator","main.py")
        print("result: ",result)        
        expectedString = """STDOUT:"Calculator App
Usage: python main.py "<expression>"
Example: python main.py "3 + 5"
", STDERR:""."""
        self.assertEqual(result,expectedString)
    
    def test_run_python_file_2(self):
        result = run_python_file("calculator","main.py", ["3 + 5"])
        print("result: ",result)        
        expectedString = """STDOUT:"┌─────────┐
│  3 + 5  │
│         │
│  =      │
│         │
│  8      │
└─────────┘
", STDERR:""."""
        self.assertEqual(result,expectedString)
    
    def test_run_python_file_3(self):
        result = run_python_file("calculator","tests.py")
        #print("result: ",result)        
       # self.assertEqual(result,expectedString)

    def test_run_python_file_4(self):
        result = run_python_file("calculator","../main.py")
        print("result: ",result)
        expectedString = 'Error: Cannot execute "../main.py" as it is outside the permitted working directory'
        self.assertEqual(result,expectedString)
    
    def test_run_python_file_5(self):
        result = run_python_file("calculator","nonexistent.py")
        print("result: ",result)
        expectedString = 'Error: Cannot execute "../main.py" as it is outside the permitted working directory'
        #self.assertEqual(result,expectedString)

    def test_run_python_file_6(self):
        result = run_python_file("calculator","lorem.txt")
        print("result: ",result)
        expectedString = 'Error: "lorem.txt" is not a Python file.'
        self.assertEqual(result,expectedString)
if __name__ == "__main__":
    unittest.main()