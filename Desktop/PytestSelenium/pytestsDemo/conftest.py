import pytest


@pytest.fixture(scope="class")
def setup():
    print("i will be executing first")
    yield
    print("i will be executing last")

@pytest.fixture()
def dataLoad():
    print("User Profile created")
    return ["vrushab","patil","vrushab@gmail.com"]