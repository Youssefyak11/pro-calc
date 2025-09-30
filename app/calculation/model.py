from __future__ import annotations
from dataclasses import dataclass
from typing import Callable

@dataclass(frozen=True)
class Calculation:
    a: float
    b: float
    op_name: str
    op: Callable[[float, float], float]

    def execute(self) -> float:
        return self.op(self.a, self.b)
