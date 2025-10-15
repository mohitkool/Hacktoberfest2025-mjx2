import ast
import os

def check_long_functions(base_dir='.', max_lines=50):
    for root, _, files in os.walk(base_dir):
        for f in files:
            if f.endswith('.py'):
                path = os.path.join(root, f)
                with open(path, encoding='utf-8') as file:
                    try:
                        tree = ast.parse(file.read(), filename=path)
                    except SyntaxError:
                        continue
                for node in ast.walk(tree):
                    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        start = node.lineno
                        end = getattr(node, 'end_lineno', start)
                        if end - start > max_lines:
                            print(f"⚠️ Function '{node.name}' in {path} has {end - start} lines")

if __name__ == "__main__":
    check_long_functions()
