import os


def get_file_size(path):
    """
    Returns file size in bytes.
    """
    return os.path.getsize(path)


def calculate_compression_ratio(original_size, compressed_size):
    """
    Calculates compression efficiency.
    """

    if original_size == 0:
        return 0

    ratio = ((original_size - compressed_size) / original_size) * 100

    return ratio