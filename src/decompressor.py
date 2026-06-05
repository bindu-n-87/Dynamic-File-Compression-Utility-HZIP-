def decompress_text(encoded_text, codes):
    """
    Decode Huffman encoded text back to original text.
    """

    reverse_codes = {v: k for k, v in codes.items()}

    current_code = ""
    decoded_text = ""

    for bit in encoded_text:

        current_code += bit

        if current_code in reverse_codes:

            decoded_text += reverse_codes[current_code]
            current_code = ""

    return decoded_text


def save_decompressed_file(path, text):
    """
    Save decompressed output to file.
    """

    with open(path, "w", encoding="utf-8") as file:
        file.write(text)