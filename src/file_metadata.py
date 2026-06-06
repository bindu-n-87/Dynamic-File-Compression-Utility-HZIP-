class FileMetadata:

    def __init__(
        self,
        filename,
        original_size,
        compressed_size,
        offset
    ):
        self.filename = filename
        self.original_size = original_size
        self.compressed_size = compressed_size
        self.offset = offset