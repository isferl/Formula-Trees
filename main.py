from src import Tree
from src.read import read_simple_formula, read_postfix_formula
from src.notation import full_notation_from_postfix

INFORMATION = """
Ввод:
1 -- ввести выражение по обычной записи
2 -- ввести выражение по постфиксной записи

Вывод:
3 -- Вывести вашу формулу в обычной записи (Много скобок)
4 -- Вывести вашу формулу в префиксной записи
5 -- Вывести вашу формулу в постфиксную записи
6 -- Вывести полную скобочную запись по постфиксной записи (много скобок), требует ввод выражения и выводит его, не меняя старое выражение
7 -- Найти производную

0 -- Выйти из программы
"""

tree = Tree()
flag_while = True
try:
    while flag_while:
        print(INFORMATION)
        q = input("Введите номер операции\n")
        if not (q.isdigit()):
            continue
        if int(q) == 0:
            flag_while = False
        elif int(q) == 1:
            tree.build_from_formula(read_simple_formula())
        elif int(q) == 2:
            tree.push(read_postfix_formula())
        elif int(q) == 3:
            print(tree.simple_full_notation())
        elif int(q) == 4:
            print(tree.prefix_notation())
        elif int(q) == 5:
            print(tree.postfix_notation())
        elif int(q) == 6:
            formula = read_postfix_formula()
            print(full_notation_from_postfix(formula))
        elif int(q) == 7:
            tree.differentiations()
except ValueError:
    print("Вначале введите выражение, а уже потом с ним можно взаимодействовать")
