def serialize_tree(root):

    result = []

    def dfs(node):

        if node is None:
            return

        if node.char is None:
            result.append("#")   # internal node
        else:
            result.append(f"{ord(node.char)}")  # store ASCII

        dfs(node.left)
        dfs(node.right)

    dfs(root)

    return ",".join(result)