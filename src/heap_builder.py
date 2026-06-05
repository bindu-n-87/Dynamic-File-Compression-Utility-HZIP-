import heapq


class HuffmanNode:
    def __init__(self, char, frequency):
        self.char = char
        self.frequency = frequency
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.frequency < other.frequency


def build_min_heap(freq_table):
    heap = []

    for char, freq in freq_table.items():
        heapq.heappush(heap, HuffmanNode(char, freq))

    return heap