"""Дифференцирование формул по дереву (модуль 3)."""
from .node import Node, has_x


def differentiation(node: Node):
    # const' = 0
    if (node.value and node.value.isdigit()) or (not (has_x(node))):
        return Node(value="0")

    # x' = 1
    elif node.value == "x":
        return Node(value="1")

    # (f(x) ± g(x))' = f(x)' ± g(x)'
    elif node.operation in "+-":
        left_derivative = differentiation(node.args[0])
        right_derivative = differentiation(node.args[1])
        return Node(operation=node.operation, args=[left_derivative, right_derivative])

    # (f(x) * g(x))' = f(x)' * g(x) + f(x) * g(x)'
    elif node.operation in "*":
        left = node.args[0]
        right = node.args[1]

        # f(x)' * g(x)
        first_term = Node(operation="*", args=[differentiation(left), right])

        # f(x) * g(x)'
        second_term = Node(operation="*", args=[left, differentiation(right)])
        return Node(operation="+", args=[first_term, second_term])

    # (f(x) / g(x))' = (f(x)' * g(x) - f(x) * g(x)') / g(x)^2
    elif node.operation in "/":
        left = node.args[0]
        right = node.args[1]

        # f(x)' * g(x) - f(x) * g(x)'
        first_term = Node(operation="*", args=[differentiation(left), right])
        second_term = Node(operation="*", args=[left, differentiation(right)])
        numerator = Node(operation="-", args=[first_term, second_term])

        # g(x)^2
        denominator = Node(operation="^", args=[right, Node(value="2")])
        return Node(operation="/", args=[numerator, denominator])

    # (f(x)^c)' = f(x)' * (c * f(x)^(c - 1))
    elif node.operation == "^" and has_x(node.args[0]) and (not has_x(node.args[1])):
        base = node.args[0]
        exponent = node.args[1]

        # f(x)^(c - 1)
        reduced_exponent = Node(operation="-", args=[exponent, Node(value="1")])
        reduced_power = Node(operation="^", args=[base, reduced_exponent])

        # c * f(x)^(c - 1)
        power_derivative = Node(operation="*", args=[exponent, reduced_power])
        return Node(operation="*", args=[differentiation(base), power_derivative])

    # (sqrt(f(x)))' = f(x)' * ((1/2) * f(x)^((1/2) - 1))
    elif node.operation == "sqrt":
        argument = node.args[0]

        # f(x)^((1/2) - 1)
        exponent = Node(operation="/", args=[Node(value="1"), Node(value="2")])
        reduced_exponent = Node(operation="-", args=[exponent, Node(value="1")])
        reduced_power = Node(operation="^", args=[argument, reduced_exponent])

        # (1/2) * f(x)^((1/2) - 1)
        coefficient = Node(operation="/", args=[Node(value="1"), Node(value="2")])
        res = Node(operation="*", args=[coefficient, reduced_power])
        return Node(operation="*", args=[differentiation(argument), res])

    # (a^f(x))' = f(x)' * (a^f(x) * ln(a)), где a — постоянное основание.
    elif node.operation == "^" and (not has_x(node.args[0])) and has_x(node.args[1]):
        base = node.args[0]
        exponent = node.args[1]

        # a^f(x) * ln(a)
        log_base = Node(operation="ln", args=[base])
        exponential_derivative = Node(operation="*", args=[node, log_base])
        return Node(operation="*", args=[differentiation(exponent), exponential_derivative])

    # (exp(f(x)))' = f(x)' * exp(f(x))
    elif node.operation == "exp":
        argument = differentiation(node.args[0])
        return Node(operation="*", args=[argument, node])

    # (ln(f(x)))' = f(x)' / f(x)
    elif node.operation == "ln":
        argument = node.args[0]
        return Node(operation="/", args=[differentiation(argument), argument])

    # log с переменным основанием, то есть (log(f(x))(g(x)))' = (ln(g(x)) / ln(f(x)))'.
    elif node.operation == "log" and has_x(node.args[0]):
        base = node.args[0]
        argument = node.args[1]

        # Теперь находим производную известных функций
        numerator = Node(operation="ln", args=[argument])
        denominator = Node(operation="ln", args=[base])
        quotient = Node(operation="/", args=[numerator, denominator])
        return differentiation(quotient)

    # (log(a)(f(x)))' = f(x)' / (f(x) * ln(a))
    elif node.operation == "log":
        base = node.args[0]
        argument = node.args[1]
        numerator = differentiation(argument)
        log_base = Node(operation="ln", args=[base])
        denominator = Node(operation="*", args=[argument, log_base])
        return Node(operation="/", args=[numerator, denominator])

    # (sin(f(x)))' = f(x)' * cos(f(x))
    elif node.operation == "sin":
        argument = node.args[0]
        cos = Node(operation="cos", args=[argument])
        return Node(operation="*", args=[differentiation(argument), cos])

    # (cos(f(x)))' = 0 - f(x)' * sin(f(x))
    elif node.operation == "cos":
        argument = node.args[0]
        sin = Node(operation="sin", args=[argument])
        product = Node(operation="*", args=[differentiation(argument), sin])
        return Node(operation="-", args=[Node(value="0"), product])

    # (tg(f(x)))' = f(x)' / cos(f(x))^2
    elif node.operation == "tg":
        argument = node.args[0]
        numerator = differentiation(argument)
        cos = Node(operation="cos", args=[argument])
        denominator = Node(operation="^", args=[cos, Node(value="2")])
        return Node(operation="/", args=[numerator, denominator])

    # (ctg(f(x)))' = 0 - f(x)' / sin(f(x))^2
    elif node.operation == "ctg":
        argument = node.args[0]
        numerator = differentiation(argument)
        sin = Node(operation="sin", args=[argument])
        denominator = Node(operation="^", args=[sin, Node(value="2")])
        quotient = Node(operation="/", args=[numerator, denominator])
        return Node(operation="-", args=[Node(value="0"), quotient])

    # f(x)^g(x) = exp(g(x) * ln(f(x)))
    elif node.operation == "^" and has_x(node.args[0]) and has_x(node.args[1]):
        base = node.args[0]
        exponent = node.args[1]

        # Теперь находим производную известных функций
        log_base = Node(operation="ln", args=[base])
        exponential_argument = Node(operation="*", args=[exponent, log_base])
        exponential = Node(operation="exp", args=[exponential_argument])
        return differentiation(exponential)
