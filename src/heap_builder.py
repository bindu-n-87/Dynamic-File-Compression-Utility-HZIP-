import heapq


class HuffmanNode:
    """
    Node used in Huffman Tree
    """

    def __init__(self, char, frequency):
        self.char = char
        self.frequency = frequency

        self.left = None
        self.right = None

    def __lt__(self, other):
        """
        Required for heap comparison
        """

        return self.frequency < other.frequency


def build_min_heap(frequency_table):
    """
    Creates Min Heap from frequency table
    """

    heap = []

    for char, freq in frequency_table.items():

        node = HuffmanNode(char, freq)

        heapq.heappush(heap, node)

    return heap