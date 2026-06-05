class BitPacker:
    """
    Converts string bits into real bytes.
    """

    def __init__(self):
        self.buffer = 0
        self.bit_count = 0
        self.bytes_array = []

    def add_bit(self, bit):
        """
        Add single bit (0 or 1) to buffer.
        """

        self.buffer = (self.buffer << 1) | int(bit)
        self.bit_count += 1

        # If we reach 8 bits → convert to byte
        if self.bit_count == 8:
            self.flush()

    def flush(self):
        """
        Convert 8-bit buffer into a byte.
        """

        self.bytes_array.append(self.buffer)
        self.buffer = 0
        self.bit_count = 0

    def get_bytes(self):
        """
        Return final byte array (handles remaining bits).
        """

        # If leftover bits exist → pad with 0s
        if self.bit_count > 0:
            self.buffer = self.buffer << (8 - self.bit_count)
            self.bytes_array.append(self.buffer)

        return bytes(self.bytes_array)