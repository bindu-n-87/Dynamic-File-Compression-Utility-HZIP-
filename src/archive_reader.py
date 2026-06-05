import struct


def read_archive(path):

    with open(path, "rb") as f:

        magic = f.read(4)
        if magic != b"HUF1":
            raise Exception("Invalid file format")

        size = struct.unpack("I", f.read(4))[0]

        tree_data = f.read(size).decode()

        encoded_data = f.read()

    return tree_data, encoded_data