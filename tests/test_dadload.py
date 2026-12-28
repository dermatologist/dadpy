from importlib.resources import files

import pytest


@pytest.fixture
def dad_fixture():
    from dadpy.dadload import DadLoad

    return DadLoad


@pytest.fixture
def test_csv_path():
    return str(files("tests.resources") / "dadpy-test.csv")


def test_load_sample(dad_fixture, test_csv_path, capsys):
    dl = dad_fixture(test_csv_path)
    print(dl.sample.head(5))
    assert dl is not None
    assert dl.sample is not None
    assert len(dl.sample) > 0


def test_load_count(dad_fixture, test_csv_path, capsys):
    dl = dad_fixture(test_csv_path)
    print(dl.count)
    assert dl.count > 1
    assert isinstance(dl.count, int)


def test_load_csv_columns(dad_fixture, test_csv_path):
    dl = dad_fixture(test_csv_path)
    assert "SUB_PROV" in dl.sample.columns
    assert "AGRP_F_D" in dl.sample.columns
    assert "GENDER" in dl.sample.columns
