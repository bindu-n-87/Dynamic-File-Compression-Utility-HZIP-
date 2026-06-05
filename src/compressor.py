from src.bit_packer import BitPacker


def compress_to_binary(text, codes):
    """
    Convert text into real binary bytes.
    """

    bit_packer = BitPacker()

    for char in text:
        binary_code = codes[char]

        for bit in binary_code:
            bit_packer.add_bit(bit)

    return bit_packer.get_bytes()


def save_binary_file(path, binary_data):
    """
    Save actual compressed binary file (.bin)
    """

    with open(path, "wb") as file:
        file.write(binary_data)