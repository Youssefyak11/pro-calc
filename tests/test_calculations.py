import pytest
from app.calculation import CalculationFactory, parse_two_floats

@pytest.mark.parametrize("op,a,b,expected", [
    ("add",2,3,5.0), ("sub",5,1,4.0), ("mul",2,4,8.0), ("div",7,2,3.5)
])
def test_factory_and_execute(op,a,b,expected):
    c = CalculationFactory.create(op, a, b)
    assert c.op_name == op
    assert c.execute() == expected

def test_factory_unknown_op():
    with pytest.raises(ValueError):
        CalculationFactory.create("pow", 2, 3)

def test_parse_two_floats_ok():
    a,b = parse_two_floats("1.5","2")
    assert a == 1.5 and b == 2.0

def test_parse_two_floats_bad():
    with pytest.raises(ValueError):
        parse_two_floats("x","2")

