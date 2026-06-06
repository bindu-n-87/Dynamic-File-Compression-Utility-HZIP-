import struct


MAGIC = b"HZIP"


def extract_archive(
    archive_path
):

    files = []

    with open(
        archive_path,
        "rb"
    ) as archive:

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

            name_length = struct.unpack(
                "I",
                archive.read(4)
            )[0]

            filename = archive.read(
                name_length
            ).decode()

            data_length = struct.unpack(
                "I",
                archive.read(4)
            )[0]

            data = archive.read(
                data_length
            )

            files.append(
                (
                    filename,
                    data
                )
            )

    return files