import os
import tempfile
from importlib.resources import files

import pytest


@pytest.fixture
def dad_fixture():
    from dadpy.dadload import DadLoad

    return DadLoad


@pytest.fixture
def dad_embedding():
    from dadpy.dadembedding import DadEmbedding

    return DadEmbedding


@pytest.fixture
def test_csv_path():
    return str(files("tests.resources") / "dadpy-test.csv")


@pytest.fixture
def temp_model_dir(tmp_path):
    return tmp_path


def test_make_list(dad_fixture, dad_embedding, test_csv_path, capsys):
    dl = dad_fixture(test_csv_path)
    de = dad_embedding(dl.sample)
    result = de.list_embed()
    print(result)
    assert len(result) > 1
    assert isinstance(result, list)


def test_embedding(dad_fixture, dad_embedding, test_csv_path, temp_model_dir, capsys):
    dl = dad_fixture(test_csv_path)
    de = dad_embedding(dl.sample)
    de.model_directory = str(temp_model_dir)
    result = de.embedding().wv.most_similar_cosmul(["ZZZZ"])
    print(result)
    assert len(result) > 0
    assert isinstance(result, list)


def test_embedding_model_saved(
    dad_fixture, dad_embedding, test_csv_path, temp_model_dir
):
    dl = dad_fixture(test_csv_path)
    de = dad_embedding(dl.sample)
    de.model_directory = str(temp_model_dir)
    de.embedding()
    model_path = os.path.join(temp_model_dir, "dadembed_gensim.bin")
    assert os.path.exists(model_path)
