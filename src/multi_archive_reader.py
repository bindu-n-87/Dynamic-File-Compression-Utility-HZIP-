import struct


def read_file_entry(archive):

    name_length = struct.unpack(
        "I",
        archive.read(4)
    )[0]

    file_name = archive.read(
        name_length
    ).decode()

    data_length = struct.unpack(
        "I",
        archive.read(4)
    )[0]

    data = archive.read(
        data_length
    )

    return file_name, data