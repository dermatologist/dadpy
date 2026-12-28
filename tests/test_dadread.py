from importlib.resources import files

import pytest


@pytest.fixture
def dad_fixture():
    from dadpy.dadload import DadLoad

    return DadLoad


@pytest.fixture
def dad_read():
    from dadpy.dadread import DadRead

    return DadRead


@pytest.fixture
def test_csv_path():
    return str(files("tests.resources") / "dadpy-test.csv")


def test_read_diagnosis(dad_fixture, dad_read, test_csv_path, capsys):
    dl = dad_fixture(test_csv_path)
    dr = dad_read(dl.sample)
    result = dr.has_diagnosis("ZZ")
    print(result)
    assert dr.count(result) > 1
    assert len(result) > 0


def test_read_treatment(dad_fixture, dad_read, test_csv_path, capsys):
    dl = dad_fixture(test_csv_path)
    dr = dad_read(dl.sample)
    result = dr.has_treatment("1Z")
    print(result)
    assert dr.count(result) > 1
    assert len(result) > 0


def test_read_comorbidity(dad_fixture, dad_read, test_csv_path, capsys):
    dl = dad_fixture(test_csv_path)
    dr = dad_read(dl.sample)
    result = dr.comorbidity("ZZ")
    print(result)
    assert isinstance(result, dict)
    assert len(result) > 0


def test_read_interventions(dad_fixture, dad_read, test_csv_path, capsys):
    dl = dad_fixture(test_csv_path)
    dr = dad_read(dl.sample)
    result = dr.interventions("1Z")
    print(result)
    assert isinstance(result, dict)
    assert len(result) > 0


def test_read_vector(dad_fixture, dad_read, test_csv_path, capsys):
    dl = dad_fixture(test_csv_path)
    dr = dad_read(dl.sample)
    result = dr.vector(dr.has_diagnosis("ZZ"), include_treatments=True)
    print(result)
    assert result is not None
    assert len(result) > 0
    assert isinstance(result.columns, object)


def test_read_vector_without_treatments(dad_fixture, dad_read, test_csv_path):
    dl = dad_fixture(test_csv_path)
    dr = dad_read(dl.sample)
    result = dr.vector(dr.has_diagnosis("ZZ"), include_treatments=False)
    assert result is not None
    assert len(result) > 0


def test_read_unknown_diagnosis(dad_fixture, dad_read, test_csv_path):
    dl = dad_fixture(test_csv_path)
    dr = dad_read(dl.sample)
    result = dr.has_diagnosis("ZZZZZZZZ")
    assert result is not None
    assert len(result) == 0
