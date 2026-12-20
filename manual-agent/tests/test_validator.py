import pytest

from agent.errors import DecisionError
from agent.validator import validate_decision


def test_valid_actions():
    validate_decision({"action": "lookup_c4_concept", "arguments": {"name": "container"}})
    validate_decision({"action": "get_audience", "arguments": {"level": "component"}})
    validate_decision({"action": "finish", "arguments": {"answer": "Готово."}})


@pytest.mark.parametrize(
    "decision",
    [
        {"action": "delete_files", "arguments": {}},  # дії немає у білому списку
        {"action": "lookup_c4_concept", "arguments": {}},  # бракує аргументу
        {"action": "lookup_c4_concept", "arguments": {"name": 42}},  # хибний тип
        {"action": "get_audience", "arguments": {"level": "   "}},  # порожній рядок
        {"action": "finish"},  # немає arguments
    ],
)
def test_invalid_decisions(decision):
    with pytest.raises(DecisionError):
        validate_decision(decision)
