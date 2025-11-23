import pytest


@pytest.mark.usefixtures("setup")


def test_fixture1(self):
    print("i am executing fixture1")

@pytest.fixture()
def test_fixture2(self):
    print("i am executing fixture2")


