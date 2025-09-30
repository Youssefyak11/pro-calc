from __future__ import annotations
from typing import Callable, Dict

def add(a: float, b: float) -> float: return a + b
def sub(a: float, b: float) -> float: return a - b
def mul(a: float, b: float) -> float: return a * b
def div(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

OPS: Dict[str, Callable[[float, float], float]] = {
    "add": add, "sub": sub, "mul": mul, "div": div,
}

