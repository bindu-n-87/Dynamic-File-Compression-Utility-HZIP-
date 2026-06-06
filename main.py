import os
import sys

from src.archive_manager import get_all_files

from src.multi_archive_writer import (
    create_archive
)

from src.multi_archive_reader import (
    extract_archive
)

from src.entry_compressor import (
    compress_file_content
)

from src.entry_decompressor import (
    decompress_file_content
)

ARCHIVE_NAME = "archive.hzip"


def compress_mode():

    files = get_all_files(
        "input_files"
    )

    files_data = []

    total_original_size = 0

    print("\n===== COMPRESSION STARTED =====\n")

    for file_path in files:

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:

            text = file.read()

        filename = os.path.basename(
            file_path
        )

        total_original_size += len(
            text.encode("utf-8")
        )

        tree_data, compressed_data = (
            compress_file_content(
                text
            )
        )

        files_data.append(
            (
                filename,
                tree_data,
                compressed_data
            )
        )

        print(
            f"Compressed: {filename}"
        )

    create_archive(
        ARCHIVE_NAME,
        files_data
    )

    archive_size = os.path.getsize(
        ARCHIVE_NAME
    )

    print("\n===== ARCHIVE REPORT =====")

    print(
        f"Files Processed : {len(files_data)}"
    )

    print(
        f"Original Size : "
        f"{total_original_size} bytes"
    )

    print(
        f"Archive Size : "
        f"{archive_size} bytes"
    )

    if total_original_size > 0:

        ratio = (
            (
                total_original_size
                - archive_size
            )
            / total_original_size
        ) * 100

        print(
            f"Compression Ratio : "
            f"{ratio:.2f}%"
        )

    print(
        f"\nArchive Created : "
        f"{ARCHIVE_NAME}"
    )


def extract_mode():

    files = extract_archive(
        ARCHIVE_NAME
    )

    os.makedirs(
        "extracted_files",
        exist_ok=True
    )

    print("\n===== EXTRACTION STARTED =====\n")

    for (
        filename,
        tree_data,
        compressed_data
    ) in files:

        restored_text = (
            decompress_file_content(
                tree_data,
                compressed_data
            )
        )

        output_path = os.path.join(
            "extracted_files",
            filename
        )

        with open(
            output_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                restored_text
            )

        print(
            f"Extracted: {filename}"
        )

    print(
        "\nExtraction Complete"
    )


def main():

    if len(sys.argv) < 2:

        print(
            "\nUsage:"
        )

        print(
            "python main.py compress"
        )

        print(
            "python main.py extract"
        )

        return

    command = sys.argv[1]

    if command == "compress":

        compress_mode()

    elif command == "extract":

        extract_mode()

    else:

        print(
            "Unknown command"
        )


if __name__ == "__main__":
    main()