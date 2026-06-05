from src.file_reader import read_file
from src.frequency_analyzer import calculate_frequency


def main():

    input_path = "input_files/sample.txt"

    content = read_file(input_path)

    if content is None:
        return

    print("\n===== FILE CONTENT =====\n")
    print(content)

    frequency_table = calculate_frequency(content)

    print("\n===== FREQUENCY TABLE =====\n")

    for char, freq in sorted(frequency_table.items()):

        if char == "\n":
            display_char = "\\n"

        elif char == " ":
            display_char = "[SPACE]"

        else:
            display_char = char

        print(f"{display_char:10} : {freq}")

    print("\n=========================\n")


if __name__ == "__main__":
    main()