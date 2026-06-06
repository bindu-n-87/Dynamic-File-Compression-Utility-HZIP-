import os
import sys

from src.archive_manager import get_all_files

from src.multi_archive_writer import (
    create_archive
)

from src.multi_archive_reader import (
    extract_archive
)

from src.extractor import (
    save_extracted_file
)


ARCHIVE_NAME = "archive.hzip"


def compress_mode():

    files = get_all_files(
        "input_files"
    )

    files_data = []

    total_original = 0

    for file_path in files:

        with open(
            file_path,
            "rb"
        ) as file:

            data = file.read()

        total_original += len(data)

        filename = os.path.basename(
            file_path
        )

        files_data.append(
            (
                filename,
                data
            )
        )

        print(
            f"Added: {filename}"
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
        f"Files Added : {len(files_data)}"
    )

    print(
        f"Original Size : "
        f"{total_original} bytes"
    )

    print(
        f"Archive Size : "
        f"{archive_size} bytes"
    )

    print(
        f"\nCreated: "
        f"{ARCHIVE_NAME}"
    )


def extract_mode():

    files = extract_archive(
        ARCHIVE_NAME
    )

    for filename, data in files:

        save_extracted_file(
            "extracted_files",
            filename,
            data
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
            "\nUsage:\n"
            "python main.py compress\n"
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