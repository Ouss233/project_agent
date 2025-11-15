file_path = 'calculator/input.txt'
with open(file_path, 'r') as f:
    operation = f.read().strip()
print(eval(operation))