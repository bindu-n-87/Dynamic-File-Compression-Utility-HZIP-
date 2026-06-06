from src.deserializer import deserialize_tree
from src.decompressor import decompress


def decompress_file_content(
    tree_data,
    compressed_data
):

    root = deserialize_tree(
        tree_data
    )

    return decompress(
        compressed_data,
        root
    )