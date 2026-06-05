from src.file_reader import read_file
from src.frequency_analyzer import calculate_frequency
from src.heap_builder import build_min_heap, HuffmanNode
from src.huffman_encoder import generate_codes

from src.compressor import compress
from src.decompressor import decompress

from src.serializer import serialize_tree
from src.deserializer import deserialize_tree

from src.archive_writer import write_archive
from src.archive_reader import read_archive


def main():

    input_path = "input_files/sample.txt"
    text = read_file(input_path)

    freq = calculate_frequency(text)

    heap = build_min_heap(freq)

    root = None

    import heapq
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        merged = HuffmanNode(None, left.frequency + right.frequency)
        merged.left = left
        merged.right = right

        heapq.heappush(heap, merged)

    root = heap[0]

    codes = generate_codes(root)

    encoded_bytes = compress(text, codes)

    tree_data = serialize_tree(root)

    archive_path = "compressed_files/archive.huff"

    write_archive(archive_path, tree_data, encoded_bytes)

    print("Compression Done → archive.huff created")

    # ---------------- DECOMPRESSION ----------------

    tree_str, encoded_data = read_archive(archive_path)

    new_root = deserialize_tree(tree_str)

    result = decompress(encoded_data, new_root)

    print("\nDECOMPRESSED TEXT:\n")
    print(result)

    if result == text:
        print("\nLOSSLESS VERIFIED")


if __name__ == "__main__":
    main()