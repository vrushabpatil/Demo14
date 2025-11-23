import pytest

from pytestsDemo.conftest import dataLoad


@pytest.mark.usefixtures("dataLoad")
class TestData:
    def test_fixture2(self, dataLoad):
        print(dataLoad[0])
