def print_tree(node, level=0):

    if node is None:
        return

    print_tree(node.right, level + 1)

    if node.char is None:
        value = f"*({node.frequency})"
    else:
        value = f"{node.char}({node.frequency})"

    print("    " * level + value)

    print_tree(node.left, level + 1)