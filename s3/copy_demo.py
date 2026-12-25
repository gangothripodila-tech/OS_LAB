import os
import sys

if len(sys.argv) != 3:
    print("Usage: python3 copy_demo.py source.txt destination.txt")
    sys.exit(1)

source = sys.argv[1]
destination = sys.argv[2]

src_fd = None
dest_fd = None

try:
    src_fd = os.open(source, os.O_RDONLY)
    print("Source file opened successfully.")

    dest_fd = os.open(destination, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    print("Destination file opened successfully.")

    while True:
        data = os.read(src_fd, 1024)

        if not data:
            break

        total = 0
        while total < len(data):
            written = os.write(dest_fd, data[total:])
            if written == 0:
                raise OSError("Write returned zero bytes")
            total += written

    print("File copied successfully.")

except OSError as e:
    print("File operation error:", e)

finally:
    if src_fd is not None:
        try:
            os.close(src_fd)
            print("Source file closed.")
        except OSError as e:
            print("Error closing source file:", e)

    if dest_fd is not None:
        try:
            os.close(dest_fd)
            print("Destination file closed.")
        except OSError as e:
            print("Error closing destination file:", e)
