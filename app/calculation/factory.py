from __future__ import annotations
from typing import Tuple
from app.operation import OPS
from .model import Calculation

def parse_two_floats(sa: str, sb: str) -> Tuple[float, float]:
    # EAFP: try casting and handle invalid numbers
    try:
        return float(sa), float(sb)
    except ValueError as e:
        raise ValueError("Both operands must be numeric.") from e

class CalculationFactory:
    # LBYL: check op exists up front
    @staticmethod
    def create(op_name: str, a: float, b: float) -> Calculation:
        if op_name not in OPS:
            raise ValueError("Unknown operation. Use add|sub|mul|div.")
        return Calculation(a=a, b=b, op_name=op_name, op=OPS[op_name])
