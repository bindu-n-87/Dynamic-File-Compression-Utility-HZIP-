import struct

MAGIC = b"HZIP"


def extract_archive(archive_path):

    files = []

    with open(archive_path, "rb") as archive:

        magic = archive.read(4)

        if magic != MAGIC:
            raise Exception(
                "Invalid HZIP archive"
            )

        file_count = struct.unpack(
            "I",
            archive.read(4)
        )[0]

        for _ in range(file_count):

            # -------------------------
            # FILE NAME
            # -------------------------

            filename_length = struct.unpack(
                "I",
                archive.read(4)
            )[0]

            filename = archive.read(
                filename_length
            ).decode("utf-8")

            # -------------------------
            # TREE DATA
            # -------------------------

            tree_length = struct.unpack(
                "I",
                archive.read(4)
            )[0]

            tree_data = archive.read(
                tree_length
            ).decode("utf-8")

            # -------------------------
            # COMPRESSED DATA
            # -------------------------

            compressed_length = struct.unpack(
                "I",
                archive.read(4)
            )[0]

            compressed_data = archive.read(
                compressed_length
            )

            files.append(
                (
                    filename,
                    tree_data,
                    compressed_data
                )
            )

    return files