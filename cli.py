import argparse
import os

from src.archive_manager import get_all_files
from src.entry_compressor import compress_file_content
from src.entry_decompressor import decompress_file_content
from src.multi_archive_writer import create_archive
from src.multi_archive_reader import extract_archive
from src.extractor import save_extracted_file


# ----------------------------
# COMPRESS COMMAND
# ----------------------------
def compress_folder(input_dir, output_file):

    files = get_all_files(input_dir)

    if not files:
        print("No files found in input directory")
        return

    archive_entries = []

    total_original = 0

    for file_path in files:

        with open(file_path, "rb") as f:
            raw_data = f.read()

        total_original += len(raw_data)

        try:
            text = raw_data.decode("utf-8")
        except:
            print(f"Skipping non-text file: {file_path}")
            continue

        filename = os.path.basename(file_path)

        tree_data, compressed_data = compress_file_content(text)

        archive_entries.append(
            (filename, tree_data, compressed_data)
        )

        print(f"Compressed: {filename}")

    create_archive(output_file, archive_entries)

    print("\n===== COMPRESSION COMPLETE =====")
    print(f"Files processed: {len(archive_entries)}")
    print(f"Original size: {total_original} bytes")
    print(f"Archive created: {output_file}")


# ----------------------------
# EXTRACT COMMAND
# ----------------------------
def extract_archive_file(input_file, output_dir):

    files = extract_archive(input_file)

    for filename, tree_data, compressed_data in files:

        restored_text = decompress_file_content(
            tree_data,
            compressed_data
        )

        save_extracted_file(
            output_dir,
            filename,
            restored_text.encode("utf-8")
        )

        print(f"Extracted: {filename}")

    print("\n===== EXTRACTION COMPLETE =====")


# ----------------------------
# INFO COMMAND
# ----------------------------
def archive_info(input_file):

    file_size = os.path.getsize(input_file)

    print("\n===== ARCHIVE INFO =====")
    print(f"File: {input_file}")
    print(f"Size: {file_size} bytes")
    print("========================\n")


# ----------------------------
# CLI PARSER
# ----------------------------
def main():

    parser = argparse.ArgumentParser(
        description="HZIP - Huffman Compression Tool"
    )

    subparsers = parser.add_subparsers(dest="command")

    # compress
    compress_parser = subparsers.add_parser("compress")
    compress_parser.add_argument("-i", "--input", required=True)
    compress_parser.add_argument("-o", "--output", required=True)

    # extract
    extract_parser = subparsers.add_parser("extract")
    extract_parser.add_argument("-i", "--input", required=True)
    extract_parser.add_argument("-o", "--output", required=True)

    # info
    info_parser = subparsers.add_parser("info")
    info_parser.add_argument("-i", "--input", required=True)

    args = parser.parse_args()

    if args.command == "compress":
        compress_folder(args.input, args.output)

    elif args.command == "extract":
        extract_archive_file(args.input, args.output)

    elif args.command == "info":
        archive_info(args.input)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()