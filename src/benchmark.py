import time
import os


class Benchmark:

    def __init__(self):
        self.start_time = 0
        self.end_time = 0

    def start(self):
        self.start_time = time.time()

    def stop(self):
        self.end_time = time.time()
        return self.end_time - self.start_time


def get_file_size(path):
    return os.path.getsize(path)


def calculate_ratio(original_size, compressed_size):

    if original_size == 0:
        return 0

    return ((original_size - compressed_size) / original_size) * 100


def print_report(
    original_files,
    archive_path,
    compression_time,
    decompression_time
):

    print("\n" + "=" * 40)
    print("        COMPRESSION BENCHMARK REPORT")
    print("=" * 40)

    # -----------------------------
    # ORIGINAL SIZE
    # -----------------------------
    total_original_size = 0

    for file in original_files:
        size = get_file_size(file)
        total_original_size += size

    # -----------------------------
    # COMPRESSED SIZE
    # -----------------------------
    compressed_size = get_file_size(archive_path)

    # -----------------------------
    # RATIO
    # -----------------------------
    ratio = calculate_ratio(
        total_original_size,
        compressed_size
    )

    # -----------------------------
    # OUTPUT
    # -----------------------------
    print(f"\nTotal Original Size   : {total_original_size} bytes")
    print(f"Compressed Archive Size: {compressed_size} bytes")

    print(f"\nCompression Reduction  : {ratio:.2f}%")

    print(f"\nCompression Time       : {compression_time:.4f} sec")
    print(f"Decompression Time     : {decompression_time:.4f} sec")

    print("\n" + "=" * 40)

    # -----------------------------
    # INSIGHT MESSAGE
    # -----------------------------
    if ratio > 0:
        print("Result: Compression successful (space saved)")
    else:
        print("Result: No compression gain (data overhead detected)")

    print("=" * 40 + "\n")