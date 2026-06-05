def decompress(encoded_bits, root):

    result = []
    node = root

    for byte in encoded_bits:

        bits = f"{byte:08b}"

        for b in bits:

            if b == "0":
                node = node.left
            else:
                node = node.right

            if node.char is not None:
                result.append(node.char)
                node = root

    return "".join(result)