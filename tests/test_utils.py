import pytest
from utils import safe_int_input, safe_date_input, parse_csv

def test_parse_csv_basic_and_trim():
    assert parse_csv("a, b , , c") == ["a", "b", "c"]
    assert parse_csv("") == []

def test_safe_int_input_valid(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "42")
    assert safe_int_input("x: ") == 42

def test_safe_int_input_invalid_then_valid(monkeypatch, capsys):
    answers = iter(["abc", "7"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    val = safe_int_input("x: ")
    out = capsys.readouterr().out
    assert val == 7
    assert "valid number" in out.lower()

def test_safe_date_input_accepts_blank(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "")
    assert safe_date_input("date: ") is None

def test_safe_date_input_valid(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "2025-12-31")
    assert safe_date_input("date: ") == "2025-12-31"

def test_safe_date_input_invalid_then_valid(monkeypatch, capsys):
    answers = iter(["31-12-2025", "2025-12-31"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    val = safe_date_input("date: ")
    out = capsys.readouterr().out
    assert val == "2025-12-31"
    assert "invalid date" in out.lower()
