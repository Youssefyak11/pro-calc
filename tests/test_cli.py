import pytest
from app.calculator import cli

def test_parse_and_run_successes():
    cli._HISTORY.clear()
    assert cli.run_once("add 2 3") == "5.0"
    assert cli.run_once("sub 5 2") == "3.0"
    assert cli.run_once("mul 2 2") == "4.0"
    assert cli.run_once("div 4 2") == "2.0"

def test_help_and_history_and_exit():
    cli._HISTORY.clear()
    assert "help" in cli.run_once("help").lower()
    h0 = cli.run_once("history")
    assert "(no history)" in h0
    cli.run_once("add 1 1")
    h1 = cli.run_once("history")
    assert "add 1.0 1.0 = 2.0" in h1
    assert cli.run_once("exit") == "EXIT"

def test_errors_and_validation():
    with pytest.raises(ValueError): cli.parse_line("unknown 1 2")
    with pytest.raises(ValueError): cli.parse_line("add 1")
    with pytest.raises(ValueError): cli.parse_line("add a b")
    assert cli.run_once("div 1 0").startswith("Error:")
    assert cli.run_once("   ") is None

