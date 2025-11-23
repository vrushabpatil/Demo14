import pytest

#@pytest.mark.skip
@pytest.mark.xfail
def test_firstProgram():
    msg = "hi"
    assert msg == "hello" ,"Test failed"

@pytest.mark.smoketest
def test_secondcreditcard():
    a= 4
    b= 6
    b= a+2 ,"addition failed"






