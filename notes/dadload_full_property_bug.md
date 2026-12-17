# Bug Report: DadLoad.full Property AttributeError

## Bug Description

In `src/dadpy/dadload.py`, the `full` property references `self._df` but the instance variable is actually named `self._dfs` (with an 's'). This causes an `AttributeError` to be raised whenever the `full` property is accessed.

### Location
- File: `src/dadpy/dadload.py`
- Line: 30

### Root Cause
The `read_sample()` method assigns to `self._dfs` (lines 18 and 20), but the `full` property tries to return `self._df` (line 30), which doesn't exist.

```python
# Line 18, 20: Instance variable is self._dfs
self._dfs = pd.read_spss(self._filepath)
self._dfs = pd.read_csv(...)

# Line 30: Property incorrectly references self._df
@property
def full(self):
    return self._df  # BUG: should be self._dfs
```

## Impact

**Severity: High**

- The `full` property is completely non-functional and will always raise `AttributeError`
- Any code attempting to use `dl.full` will fail
- This is a breaking bug for any user trying to access the `full` property

## Proposed Fix

Change line 30 from:
```python
return self._df
```

To:
```python
return self._dfs
```

## Test Plan

### Regression Test
Created: `tests/test_dadload_full_property.py`

The test verifies that accessing the `full` property raises an `AttributeError` due to the missing `_df` attribute.

### Validation Steps
1. Run the regression test to confirm the bug exists (test should pass by confirming the error)
2. Apply the fix
3. Update the regression test to verify the fix works (full property should be accessible)
4. Run all existing tests to ensure no regressions

### Existing Tests
- `tests/test_dadload.py` - Tests for `sample` and `count` properties (these work correctly)
- `tests/test_dadread.py` - Tests for DadRead class
- `tests/test_dadembedding.py` - Tests for DadEmbedding class

## Fix Implementation

After applying the fix:
```python
@property
def full(self):
    return self._dfs  # Fixed: now correctly references self._dfs
```

## Validation Results

[To be completed after running tests]
