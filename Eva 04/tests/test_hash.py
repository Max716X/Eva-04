from src.main import sha256_file
import hashlib
import os

def test_hash(tmp_path):
    p = tmp_path / "tmp.txt"
    p.write_text("hola", encoding="utf-8")

    expected = hashlib.sha256(b"hola").hexdigest()

    assert sha256_file(str(p)) == expected
