from src.bit_packer import BitPacker


def text_to_bits(text, codes):

    result = ""

    for ch in text:
        result += codes[ch]

    return result


def compress(text, codes):

    bit_string = text_to_bits(text, codes)

    packer = BitPacker()
    packer.add_bits(bit_string)

    return packer.get_bytes()