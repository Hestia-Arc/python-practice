import os

prg = './hello_00.py'

def test_exists():
    assert os.path.isfile(prg)