from src.heap_builder import HuffmanNode


def deserialize_tree(data):

    values = data.split(",")
    index = [0]

    def build():

        if index[0] >= len(values):
            return None

        val = values[index[0]]
        index[0] += 1

        if val == "#":
            node = HuffmanNode(None, 0)
            node.left = build()
            node.right = build()
            return node

        else:
            char = chr(int(val))
            return HuffmanNode(char, 0)

    return build()