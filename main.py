from src.file_reader import read_file
from src.frequency_analyzer import calculate_frequency
from src.heap_builder import build_min_heap
from src.huffman_tree import build_huffman_tree
from src.tree_visualizer import print_tree
from src.huffman_encoder import generate_codes
from src.compressor import (compress_text, save_compressed_file)
from src.decompressor import (decompress_text, save_decompressed_file)

import heapq


def main():

    input_path = "input_files/sample.txt"

    # Read file
    content = read_file(input_path)

    if content is None:
        return

    # Display file content
    print("\n===== FILE CONTENT =====\n")
    print(content)

    # Generate frequency table
    frequency_table = calculate_frequency(content)

    print("\n===== FREQUENCY TABLE =====\n")

    for char, freq in sorted(frequency_table.items()):

        if char == "\n":
            display_char = "\\n"

        elif char == " ":
            display_char = "[SPACE]"

        else:
            display_char = char

        print(f"{display_char:10} : {freq}")

    print("\n=========================\n")

    # Build Min Heap
    heap = build_min_heap(frequency_table)

    print("\n===== MIN HEAP CONTENT =====\n")

    temp_heap = heap.copy()

    while temp_heap:

        node = heapq.heappop(temp_heap)

        display_char = repr(node.char)

        print(
            f"Character: {display_char:10} "
            f"Frequency: {node.frequency}"
        )

    print("\n============================\n")

    root = build_huffman_tree(heap)

    print("\n===== HUFFMAN TREE =====\n")

    print_tree(root)

    print("\n========================\n") 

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

    encoded_text = compress_text(content, codes)

    print("\n===== COMPRESSED DATA =====\n")

    preview_length = min(200, len(encoded_text))

    print(encoded_text[:preview_length])

    if len(encoded_text) > 200:
        print("...")

    print("\n===========================\n")

    compressed_path = (
        "compressed_files/compressed.txt"
    )

    save_compressed_file(
        compressed_path,
        encoded_text
    )

    print(
        f"Compressed file saved at:\n"
        f"{compressed_path}"
    )

    decompressed_text = decompress_text(
        encoded_text,
        codes
    )

    print("\n===== DECOMPRESSED TEXT =====\n")

    print(decompressed_text)

    print("\n=============================\n")

    decompressed_path = (
        "decompressed_files/decompressed.txt"
    )

    save_decompressed_file(
        decompressed_path,
        decompressed_text
    )

    print(
        f"Decompressed file saved at:\n"
        f"{decompressed_path}"
    )

    if content == decompressed_text:
        print("\nVERIFICATION SUCCESSFUL: Lossless Compression")
    else:
        print("\nVERIFICATION FAILED")

if __name__ == "__main__":
    main()