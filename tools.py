# tools.py
import ast
import operator

# ---- simple math ----
ops = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv,
}

def math_tool(expression: str) -> str:
    """Safely evaluate a + - * / expression, e.g. '12 + 5 * 3'."""
    try:
        tree = ast.parse(expression, mode='eval')
        if not isinstance(tree.body, ast.BinOp):
            return "Only binary ops (+-*/)"
        # whitelist allowed nodes
        for node in ast.walk(tree.body):
            if not isinstance(node, (ast.Expression, ast.BinOp, ast.UnaryOp,
                                    ast.Num, ast.NameConstant, ast.Load)):
                return "Invalid expression"
        return str(eval(compile(tree, '', 'eval'), {"__builtins__": {}}, ops))
    except Exception as e:
        return f"Error: {e}"

# ---- run python code ----
def run_code_tool(code: str) -> str:
    """Execute safe Python code (no imports, no file system)."""
    try:
        local = {}
        exec(code, {"__builtins__": {}}, local)
        return f"Result → {local.get('result')}"
    except Exception as e:
        return f"Error: {e}"
    

# text_tools.py
def summarize_text(text: str) -> str:
    """
    Summarizes input text using AI.
    """
    from google.generativeai import GenerativeModel
    model = GenerativeModel("gemini-2.5-flash")
    chat = model.start_chat()
    response = chat.send_message(f"Summarize this text in 3 lines: {text}")
    return response.text

def correct_grammar(text: str) -> str:
    """
    Corrects grammar and improves text.
    """
    from google.generativeai import GenerativeModel
    model = GenerativeModel("gemini-2.5-flash")
    chat = model.start_chat()
    response = chat.send_message(f"Correct grammar and improve: {text}")
    return response.text
