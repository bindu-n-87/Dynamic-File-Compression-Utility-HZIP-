from src.file_reader import read_file


def main():

    input_path = "input_files/sample.txt"

    content = read_file(input_path)

    if content:

        print("\n===== FILE CONTENT =====\n")
        print(content)

        print("\n========================\n")


if __name__ == "__main__":
    main()