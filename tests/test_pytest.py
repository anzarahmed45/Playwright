import pytest


@pytest.mark.smoke
def test_simple_assertion():
    assert 2 + 2 == 4


def test_fixture_example(sample_name):
    assert sample_name == "pytest"


@pytest.mark.parametrize("value, expected", [(1, 1), (2, 4), (3, 9)])
def test_parameterized_square(value, expected):
    assert value * value == expected


@pytest.mark.sanity
def test_string_examples():
    text = "Pytest Basics"
    assert text.lower().startswith("pytest")


@pytest.mark.skip(reason="Demo skip")
def test_skip_example():
    assert False


@pytest.mark.xfail(reason="Demo xfail")
def test_xfail_example():
    assert 1 == 2
