import pytest
from Lab11_rosey_1 import normalize_rotation 

def test_postive_no_full_rotation():
    assert normalize_rotation(100) == 100

def test_positive_full_rotation():
    assert normalize_rotation(460) == 100

def test_positive_multiple_rotations():
    assert normalize_rotation(820) == 100

def test_negative():
    assert normalize_rotation(-100) == 260

def test_negative_full_rotation():
    assert normalize_rotation(-460) == 260

def test_negative_multiple_rotations():
    assert normalize_rotation(-820) == 260

def test_non_numeric():
    with pytest.raises(TypeError):
        normalize_rotation("hello")