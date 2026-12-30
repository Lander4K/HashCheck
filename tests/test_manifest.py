from hashcheck.manifest import create_manifest

def test_create_manifest():
    assert create_manifest("src/hashcheck/hasher.py") == 'b4e689f067d09291dbf5ed44aa94d6caee6002155e59115bd8099ea2137c682d'

def test_verify_manifest(tmp_path): 
    