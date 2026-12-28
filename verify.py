import pathlib
import sys
import struct

def read_png_dimensions(data: bytes) -> tuple[int, int]:
    # PNG signature is 8 bytes
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("Invalid PNG signature")
    # After signature, first chunk should be IHDR
    # Chunk layout: length (4), type (4), data (length), CRC (4)
    offset = 8
    while offset < len(data):
        if offset + 8 > len(data):
            raise ValueError("Incomplete PNG chunk header")
        length = struct.unpack('>I', data[offset:offset+4])[0]
        ctype = data[offset+4:offset+8]
        offset += 8
        if ctype == b'IHDR':
            if length < 8:
                raise ValueError("IHDR chunk too short")
            width, height = struct.unpack('>II', data[offset:offset+8])
            return width, height
        # Skip chunk data + CRC
        offset += length + 4
    raise ValueError("IHDR chunk not found")

def main() -> None:
    img_path = pathlib.Path(__file__).resolve().parent / "entry.png"
    if not img_path.is_file():
        print("Missing entry.png", file=sys.stderr)
        sys.exit(1)
    data = img_path.read_bytes()
    size = len(data)
    if size > 1048576:
        print(f"File size {size} exceeds 1 MiB", file=sys.stderr)
        sys.exit(1)
    try:
        width, height = read_png_dimensions(data)
    except Exception as e:
        print(f"PNG validation error: {e}", file=sys.stderr)
        sys.exit(1)
    if width > 1024 or height > 1024:
        print(f"Image dimensions {width}x{height} exceed 1024x1024", file=sys.stderr)
        sys.exit(1)
    print(f"OK: size={size} bytes, dimensions={width}x{height}")

if __name__ == "__main__":
    main()
