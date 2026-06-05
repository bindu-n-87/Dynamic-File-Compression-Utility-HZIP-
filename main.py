from src.file_reader import read_file
from src.frequency_analyzer import calculate_frequency
from src.heap_builder import build_min_heap
from src.huffman_tree import build_huffman_tree
from src.tree_visualizer import print_tree
from src.huffman_encoder import generate_codes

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


if __name__ == "__main__":
    main()