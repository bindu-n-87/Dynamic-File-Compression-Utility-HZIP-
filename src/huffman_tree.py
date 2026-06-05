import heapq


def build_huffman_tree(heap):
    """
    Build Huffman Tree using Min Heap
    """

    while len(heap) > 1:

        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        merged_frequency = (
            left.frequency +
            right.frequency
        )

        parent = type(left)(
            char=None,
            frequency=merged_frequency
        )

        parent.left = left
        parent.right = right

        heapq.heappush(heap, parent)

    return heap[0]