from handle import format_handle
import pytest

def test_valid_handles():
    assert format_handle(" @John_doe ") == "@john_doe"
    assert format_handle("Coder112") == "@coder112"
    assert format_handle("@devs") == "@devs"
    assert format_handle("123456789012345") == "@123456789012345"

def test_invalid_length():
    with pytest.raises(ValueError, match="Invalid handle length"):
        format_handle("1234567890123456")
    with pytest.raises(ValueError, match="Invalid handle length"):
        format_handle("12")
    with pytest.raises(ValueError, match="Invalid handle length"):
        format_handle("@1234567890123456")
    with pytest.raises(ValueError, match="Invalid handle length"):
        format_handle("@12")    

def test_invalid_type():
    with pytest.raises(TypeError, match="Handle must be a string"):
        format_handle(True)    
    with pytest.raises(TypeError, match="Handle must be a string"):
        format_handle(1234)
    with pytest.raises(TypeError, match="Handle must be a string"):
        format_handle(None)

def test_middle_spaces():
    with pytest.raises(ValueError, match="Handle cannot contain spaces"):
        format_handle("John doer 123")