import hashlib
import sys
import os

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    if len(sys.argv) != 2:
        print("Uso: sha256 <archivo>")
        sys.exit(1)

    archivo = sys.argv[1]

    if not os.path.exists(archivo):
        print("El archivo no existe.")
        sys.exit(1)

    print(sha256_file(archivo))

if __name__ == "__main__":
    main()
