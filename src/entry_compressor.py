from src.frequency_analyzer import calculate_frequency
from src.heap_builder import build_min_heap, HuffmanNode
from src.huffman_encoder import generate_codes
from src.serializer import serialize_tree
from src.compressor import compress

import heapq


def compress_file_content(text):

    freq = calculate_frequency(text)

    heap = build_min_heap(freq)

    while len(heap) > 1:

        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        parent = HuffmanNode(
            None,
            left.frequency + right.frequency
        )

        parent.left = left
        parent.right = right

        heapq.heappush(heap, parent)

    root = heap[0]

    codes = generate_codes(root)

    compressed_data = compress(
        text,
        codes
    )

    tree_data = serialize_tree(root)

    return tree_data, compressed_data