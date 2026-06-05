def compress_text(text, codes):
    """
    Convert text into Huffman encoded binary string.
    """

    encoded_text = ""

    for char in text:
        encoded_text += codes[char]

    return encoded_text


def save_compressed_file(output_path, encoded_text):
    """
    Save compressed content.
    """

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(encoded_text)