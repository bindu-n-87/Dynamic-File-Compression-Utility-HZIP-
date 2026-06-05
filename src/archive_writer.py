import struct


def write_archive(path, tree_data, encoded_bytes):

    with open(path, "wb") as f:

        # MAGIC HEADER
        f.write(b"HUF1")

        # TREE SIZE
        tree_bytes = tree_data.encode()
        f.write(struct.pack("I", len(tree_bytes)))

        # TREE
        f.write(tree_bytes)

        # COMPRESSED DATA
        f.write(encoded_bytes)