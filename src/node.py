class Node:
    def __init__(self, value=None, operation=None, args=()):
        self.value = value
        self.operation = operation
        self.args = list(args)


def has_x(node: Node) -> bool:
    if node.value == "x":
        return True
    if node.value and node.value.isdigit():
        return False
    return any([has_x(i) for i in node.args])
