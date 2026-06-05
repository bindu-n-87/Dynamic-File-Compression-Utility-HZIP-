class BitPacker:

    def __init__(self):
        self.bits = []
        self.bytes_out = []

    def add_bits(self, bit_string):

        for b in bit_string:
            self.bits.append(b)

            if len(self.bits) == 8:
                self.flush()

    def flush(self):

        byte = 0

        for b in self.bits:
            byte = (byte << 1) | int(b)

        self.bytes_out.append(byte)
        self.bits = []

    def get_bytes(self):

        if self.bits:
            while len(self.bits) < 8:
                self.bits.append("0")
            self.flush()

        return bytes(self.bytes_out)