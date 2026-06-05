def generate_codes(root):
    """
    Generate Huffman codes from tree.
    """

    codes = {}

    def dfs(node, current_code):

        if node is None:
            return

        # Leaf node
        if node.char is not None:

            # Special case:
            # single character file

            if current_code == "":
                current_code = "0"

            codes[node.char] = current_code
            return

        dfs(node.left, current_code + "0")
        dfs(node.right, current_code + "1")

    dfs(root, "")

    return codes