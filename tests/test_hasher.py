import pytest
from hashcheck.hasher import calculate_hash

def test_calculate_hash(tmp_path):
    d = tmp_path / 'sub'
    d.mkdir()
    p = d / "hello.txt"
    p.write_text("Hello World")
    assert calculate_hash(p) == 'a591a6d40bf420404a011733cfb7b190d62c65bf0bcda32b57b277d9ad9f146e'

def test_calculate_hash_empty_file(tmp_path):
    d = tmp_path / 'sub'
    d.mkdir()
    p = d / "test.txt"
    p.write_bytes(b"")
    assert calculate_hash(p) == 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'

def test_calculate_hash_file_not_found(tmp_path):
    p = tmp_path / 'this_file_does_not_exist.txt'

    with pytest.raises(FileNotFoundError):
        calculate_hash(p)