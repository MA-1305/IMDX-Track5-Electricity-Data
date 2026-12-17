
from pathlib import Path
import zipfile

folder = Path("data/raw/energy_institute")

for file in folder.iterdir():

    print("\nFile:", file.name)
    print("Size:", file.stat().st_size, "bytes")

    with open(file, "rb") as f:
        header = f.read(20)

    print("File signature:", header)

    if zipfile.is_zipfile(file):
        print("Format: ZIP-based file (possibly XLSX)")
    elif header.startswith(b"\xD0\xCF\x11\xE0"):
        print("Format: Older Excel XLS")
    else:
        print("Format: Not recognised as standard Excel")
