"""Вывод префиксной, постфиксной и скобочной записи (модули 1 и 4–8)."""
from .node import Node
from .parsing import is_number


def prefix_notation(node: Node):
    if not (node.args):
        return f"{node.value}"
    return f"{node.operation} {" ".join(prefix_notation(i) for i in node.args)}"


def postfix_notation(node: Node):
    if not (node.args):
        return f"{node.value}"
    return f"{" ".join(postfix_notation(i) for i in node.args)} {node.operation}"


def simple_full_notation(node: Node):
    if not (node.args):
        return f"{node.value}"
    if node.operation in "+-*/^":
        return f"({simple_full_notation(node.args[0])}{node.operation}{simple_full_notation(node.args[1])})"
    if node.operation == "log":
        base_node, argument_node = node.args
        base = simple_full_notation(base_node)
        argument = simple_full_notation(argument_node)

        if not is_number(base) and not base.startswith("("):
            base = f"({base})"

        return f"log{base}({argument})"
    return f"{node.operation}({simple_full_notation(node.args[0])})"


def full_notation_from_postfix(formula: str) -> str:
    stack = []
    for element in formula.split():
        if element in "+-*/^":
            left, right = stack[-2:]
            del stack[-2:]
            stack.append(f"({left}{element}{right})")
        elif element in ["sin", "cos", "tg", "ctg", "sqrt", "ln", "exp"]:
            temp = f"{element}({stack[-1]})"
            del stack[-1]
            stack.append(temp)
        elif element == "log":
            base, argument = stack[-2:]
            del stack[-2:]
            if not is_number(base) and not base.startswith("("):
                base = f"({base})"
            log = f"log{base}({argument})"
            stack.append(log)
        else:
            stack.append(element)
    return stack[0]
