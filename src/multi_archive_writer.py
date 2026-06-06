import struct

MAGIC = b"HZIP"


def create_archive(archive_path, files_data):
    """
    files_data format:

    [
        (
            filename,
            tree_data,
            compressed_data
        ),
        ...
    ]
    """

    with open(archive_path, "wb") as archive:

        # Archive Header
        archive.write(MAGIC)

        # Number of files
        archive.write(
            struct.pack(
                "I",
                len(files_data)
            )
        )

        for (
            filename,
            tree_data,
            compressed_data
        ) in files_data:

            filename_bytes = filename.encode("utf-8")
            tree_bytes = tree_data.encode("utf-8")

            # -------------------------
            # FILE NAME
            # -------------------------

            archive.write(
                struct.pack(
                    "I",
                    len(filename_bytes)
                )
            )

            archive.write(filename_bytes)

            # -------------------------
            # TREE DATA
            # -------------------------

            archive.write(
                struct.pack(
                    "I",
                    len(tree_bytes)
                )
            )

            archive.write(tree_bytes)

            # -------------------------
            # COMPRESSED DATA
            # -------------------------

            archive.write(
                struct.pack(
                    "I",
                    len(compressed_data)
                )
            )

            archive.write(compressed_data)