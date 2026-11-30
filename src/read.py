from .Tree import Tree


def read_simple_formula():
    flag_formula = True
    tree = Tree()
    while flag_formula:
        try:
            formula = input("Введите вашу формулу\n").strip().replace(" ", "").lower()
            tree.validate_formula(formula)
            flag_formula = False
        except:
            print("Введите корректную формулу")
    return formula


def read_postfix_formula():
    flag_formula = True
    tree = Tree()
    while flag_formula:
        try:
            formula = input("Введите вашу формулу\n").strip().lower()
            while "  " in formula:
                formula = formula.replace("  ", " ")
            tree.validate_postfix(formula)
            flag_formula = False
        except:
            print("Введите корректную формулу")
    return formula
