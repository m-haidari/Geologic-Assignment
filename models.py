class ImageMetadata:
    def __init__(self, filename: str, metadata: dict):
        self.filename = filename
        self.metadata = metadata

    def __repr__(self):
        return f"ImageMetadata(filename={self.filename})"