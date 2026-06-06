import struct


MAGIC = b"HZIP"


def create_archive(
    archive_path,
    files_data
):

    with open(
        archive_path,
        "wb"
    ) as archive:

        archive.write(MAGIC)

        archive.write(
            struct.pack(
                "I",
                len(files_data)
            )
        )

        for filename, data in files_data:

            name_bytes = filename.encode()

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