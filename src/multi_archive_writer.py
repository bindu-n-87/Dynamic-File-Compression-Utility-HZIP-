import struct


def write_file_entry(
    archive,
    file_name,
    data
):

    name_bytes = file_name.encode()

    archive.write(
        struct.pack(
            "I",
            len(name_bytes)
        )
    )

    archive.write(name_bytes)

    archive.write(
        struct.pack(
            "I",
            len(data)
        )
    )

    archive.write(data)