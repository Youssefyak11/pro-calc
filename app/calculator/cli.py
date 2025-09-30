from __future__ import annotations
from typing import List, Tuple
from app.calculation import Calculation, CalculationFactory, parse_two_floats

BANNER = "Pro REPL Calculator — type 'help' for instructions, 'history' to view, 'exit' to quit."

HELP = (
    "Commands:\n"
    "  add a b  -> a + b\n"
    "  sub a b  -> a - b\n"
    "  mul a b  -> a * b\n"
    "  div a b  -> a / b (b != 0)\n"
    "  help     -> show this help\n"
    "  history  -> show prior calculations\n"
    "  exit     -> quit\n"
)

_HISTORY: List[Tuple[Calculation, float]] = []

def parse_line(line: str):
    parts = line.strip().split()
    if not parts: return ("",)
    cmd = parts[0].lower()
    if cmd in ("exit","quit","q"): return ("exit",)
    if cmd == "help": return ("help",)
    if cmd == "history": return ("history",)
    if cmd not in ("add","sub","mul","div"):
        raise ValueError("Unknown command. Type 'help' for options.")
    if len(parts) != 3:
        raise ValueError("Usage: <op> <a> <b> (e.g., 'add 2 3')")
    a, b = parse_two_floats(parts[1], parts[2])  # EAFP inside
    return (cmd, a, b)

def run_once(line: str) -> str | None:
    parsed = parse_line(line)
    if parsed == ("",): return None
    if parsed == ("help",): return HELP
    if parsed == ("history",):
        if not _HISTORY: return "(no history)"
        return "\n".join([f"{i+1}. {c.op_name} {c.a} {c.b} = {res}" for i,(c,res) in enumerate(_HISTORY)])
    if parsed == ("exit",): return "EXIT"

    cmd, a, b = parsed  # type: ignore[misc]
    try:
        calc = CalculationFactory.create(cmd, a, b)
        res = calc.execute()
        _HISTORY.append((calc, res))
        return str(res)
    except ValueError as e:
        return f"Error: {e}"

def main() -> None:  # pragma: no cover
    print(BANNER)
    while True:
        try:
            line = input("> ")
        except EOFError:
            print()
            break
        out = run_once(line)
        if out == "EXIT":
            break
        if out:
            print(out)

if __name__ == "__main__":  # pragma: no cover
    main()

