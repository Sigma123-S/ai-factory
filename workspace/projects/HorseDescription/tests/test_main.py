import pytest
from horses import Horse, HorseType
from describe_horse import describe_horse

@pytest.fixture
def sample_horse():
    return Horse("John", "Brown", HorseType.Gelding)

def test_describe_horse(sample_horse):
    description = describe_horse(sample_horse)
    assert "John" in description
    assert "Brown" in description
    assert "Gelding" in description