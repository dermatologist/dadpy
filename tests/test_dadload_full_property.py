"""
Regression test for DadLoad.full property AttributeError bug.

The full property previously referenced self._df but the instance variable 
is self._dfs. This caused an AttributeError when the full property was accessed.

Bug fix: Changed self._df to self._dfs in the full property.
"""
import pytest
from pkg_resources import resource_filename


@pytest.fixture
def dad_fixture():
    from src.dadpy.dadload import DadLoad
    return DadLoad


def test_full_property_access(dad_fixture):
    """Test that the full property can be accessed without raising AttributeError.
    
    This is a regression test for the bug where full property referenced
    self._df instead of self._dfs, causing AttributeError.
    
    After fix: full property should return the same dataframe as sample property.
    """
    dl = dad_fixture(resource_filename('tests.resources', 'dadpy-test.csv'))
    
    # This should not raise AttributeError after the fix
    full = dl.full
    
    # Verify full property returns a valid dataframe
    assert full is not None
    assert len(full) > 0
    
    # full and sample should return the same data (since only sample is loaded)
    sample = dl.sample
    assert full.equals(sample)
