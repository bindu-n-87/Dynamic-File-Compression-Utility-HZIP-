from src.file_reader import read_file
from src.frequency_analyzer import calculate_frequency
from src.heap_builder import build_min_heap
from src.huffman_tree import build_huffman_tree
from src.huffman_encoder import generate_codes
from src.tree_visualizer import print_tree

from src.compressor import compress_to_binary, save_binary_file
from src.decompressor import decompress_text, save_decompressed_file

from src.utils import (
    get_file_size,
    calculate_compression_ratio
)

import heapq


def main():

    # -------------------------------
    # STEP 1: READ INPUT FILE
    # -------------------------------
    input_path = "input_files/sample.txt"
    content = read_file(input_path)

    if content is None:
        return

    print("\n===== FILE CONTENT =====\n")
    print(content)

    # -------------------------------
    # STEP 2: FREQUENCY TABLE
    # -------------------------------
    frequency_table = calculate_frequency(content)

    print("\n===== FREQUENCY TABLE =====\n")

    for char, freq in sorted(frequency_table.items()):
        if char == " ":
            display_char = "[SPACE]"
        elif char == "\n":
            display_char = "\\n"
        else:
            display_char = char

        print(f"{display_char:10} : {freq}")

    print("\n===========================\n")

    # -------------------------------
    # STEP 3: BUILD MIN HEAP
    # -------------------------------
    heap = build_min_heap(frequency_table)

    print("\n===== MIN HEAP (ORDERED VIEW) =====\n")

    temp_heap = heap.copy()
    while temp_heap:
        node = heapq.heappop(temp_heap)
        print(f"{repr(node.char):10} -> {node.frequency}")

    print("\n====================================\n")

    # -------------------------------
    # STEP 4: BUILD HUFFMAN TREE
    # -------------------------------
    root = build_huffman_tree(heap)

    print("\n===== HUFFMAN TREE =====\n")
    print_tree(root)
    print("\n========================\n")

    # -------------------------------
    # STEP 5: GENERATE HUFFMAN CODES
    # -------------------------------
    codes = generate_codes(root)

    print("\n===== HUFFMAN CODES =====\n")

    for char, code in sorted(codes.items()):
        if char == " ":
            display_char = "[SPACE]"
        elif char == "\n":
            display_char = "\\n"
        else:
            display_char = char

        print(f"{display_char:10} : {code}")

    print("\n=========================\n")

    # -------------------------------
    # STEP 6: BIT-LEVEL COMPRESSION
    # -------------------------------
    binary_data = compress_to_binary(content, codes)

    compressed_path = "compressed_files/compressed.bin"

    save_binary_file(compressed_path, binary_data)

    print("\n===== BINARY COMPRESSION DONE =====\n")
    print(f"Binary file saved at: {compressed_path}")
    print(f"Compressed Size (bytes): {len(binary_data)}")

    # -------------------------------
    # STEP 7: DECOMPRESSION
    # -------------------------------
    decompressed_text = decompress_text(binary_data, codes)

    print("\n===== DECOMPRESSED TEXT =====\n")
    print(decompressed_text)
    print("\n=============================\n")

    decompressed_path = "decompressed_files/decompressed.txt"

    save_decompressed_file(decompressed_path, decompressed_text)

    # -------------------------------
    # STEP 8: VERIFICATION
    # -------------------------------
    if content == decompressed_text:
        print("\nVERIFICATION SUCCESSFUL: Lossless Compression\n")
    else:
        print("\nVERIFICATION FAILED\n")

    # -------------------------------
    # STEP 9: ANALYTICS REPORT
    # -------------------------------
    original_size = get_file_size(input_path)
    compressed_size = get_file_size(compressed_path)

    compression_ratio = calculate_compression_ratio(
        original_size,
        compressed_size
    )

    print("\n===== COMPRESSION REPORT =====\n")
    print(f"Original Size   : {original_size} bytes")
    print(f"Compressed Size : {compressed_size} bytes")
    print(f"Efficiency      : {compression_ratio:.2f}% reduction")
    print("\n==============================\n")


if __name__ == "__main__":
    main()