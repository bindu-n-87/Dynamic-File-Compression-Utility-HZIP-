from src.file_reader import read_file
from src.frequency_analyzer import calculate_frequency
from src.heap_builder import build_min_heap
from src.huffman_tree import build_huffman_tree
from src.huffman_encoder import generate_codes
from src.compressor import (
    compress_text,
    save_compressed_file
)
from src.decompressor import (
    decompress_text,
    save_decompressed_file
)
from src.utils import (
    get_file_size,
    calculate_compression_ratio
)
import heapq


def main():

    # ---------------------------
    # INPUT FILE PATH
    # ---------------------------
    input_path = "input_files/sample.txt"
    compressed_path = "compressed_files/compressed.txt"
    decompressed_path = "decompressed_files/decompressed.txt"

    # ---------------------------
    # STEP 1: READ FILE
    # ---------------------------
    content = read_file(input_path)

    if content is None:
        return

    print("\n===== ORIGINAL FILE CONTENT =====\n")
    print(content)

    # ---------------------------
    # STEP 2: FREQUENCY TABLE
    # ---------------------------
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

    # ---------------------------
    # STEP 3: BUILD MIN HEAP
    # ---------------------------
    heap = build_min_heap(frequency_table)

    # ---------------------------
    # STEP 4: BUILD HUFFMAN TREE
    # ---------------------------
    root = build_huffman_tree(heap)

    print("\n===== HUFFMAN TREE GENERATED =====\n")

    # ---------------------------
    # STEP 5: GENERATE CODES
    # ---------------------------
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

    # ---------------------------
    # STEP 6: COMPRESS TEXT
    # ---------------------------
    encoded_text = compress_text(content, codes)

    print("\n===== COMPRESSED DATA (PREVIEW) =====\n")
    print(encoded_text[:200])
    print("... (truncated)\n")

    save_compressed_file(compressed_path, encoded_text)

    print(f"Compressed file saved at: {compressed_path}")

    # ---------------------------
    # STEP 7: DECOMPRESS TEXT
    # ---------------------------
    decompressed_text = decompress_text(encoded_text, codes)

    print("\n===== DECOMPRESSED TEXT =====\n")
    print(decompressed_text)

    save_decompressed_file(decompressed_path, decompressed_text)

    print(f"\nDecompressed file saved at: {decompressed_path}")

    # ---------------------------
    # STEP 8: VERIFICATION
    # ---------------------------
    if content == decompressed_text:
        print("\nVERIFICATION SUCCESSFUL: Lossless Compression")
    else:
        print("\nVERIFICATION FAILED")

    # ---------------------------
    # STEP 9: COMPRESSION REPORT
    # ---------------------------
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