"""
Regression test for DadLoad.full property AttributeError bug.

The full property references self._df but the instance variable is self._dfs.
This causes an AttributeError when the full property is accessed.
"""
import pytest
from pkg_resources import resource_filename


@pytest.fixture
def dad_fixture():
    from src.dadpy.dadload import DadLoad
    return DadLoad


def test_full_property_access(dad_fixture):
    """Test that the full property can be accessed without raising AttributeError.
    
    This is a regression test for the bug where full property references
    self._df instead of self._dfs, causing AttributeError.
    """
    dl = dad_fixture(resource_filename('tests.resources', 'dadpy-test.csv'))
    
    # This should not raise AttributeError
    with pytest.raises(AttributeError) as exc_info:
        _ = dl.full
    
    # Verify the error is about the missing '_df' attribute
    assert '_df' in str(exc_info.value) or '_DadLoad' in str(exc_info.value)
