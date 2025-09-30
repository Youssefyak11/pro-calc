import math, pytest
from app.operation import add, sub, mul, div

@pytest.mark.parametrize("a,b,expected", [(0,0,0),(2,3,5),(-1,1,0),(1.5,2.5,4.0)])
def test_add(a,b,expected): assert add(a,b) == expected

@pytest.mark.parametrize("a,b,expected", [(5,3,2),(0,3,-3),(-2,-2,0),(2.5,1.2,1.3)])
def test_sub(a,b,expected): assert math.isclose(sub(a,b), expected, rel_tol=1e-9)

@pytest.mark.parametrize("a,b,expected", [(4,3,12),(-2,3,-6),(1.5,2,3.0),(0,99,0)])
def test_mul(a,b,expected): assert mul(a,b) == expected

@pytest.mark.parametrize("a,b,expected", [(10,2,5.0),(7,2,3.5),(-9,3,-3.0)])
def test_div(a,b,expected): assert div(a,b) == expected

def test_div_zero():
    with pytest.raises(ValueError):
        div(1,0)

