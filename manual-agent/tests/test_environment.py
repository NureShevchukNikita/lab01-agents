from agent.environment import NOT_FOUND, get_audience, lookup_c4_concept


def test_existing_concept():
    assert lookup_c4_concept("container").startswith("container:")


def test_name_is_normalized():
    assert lookup_c4_concept("  System Context ").startswith("system-context:")
    assert lookup_c4_concept("software_system").startswith("software-system:")


def test_unknown_concept():
    assert lookup_c4_concept("deployment").startswith(NOT_FOUND)


def test_audience_valid_and_alias():
    assert get_audience("container").startswith("container audience:")
    assert get_audience("Level 1").startswith("system-context audience:")


def test_audience_non_diagram_level():
    assert get_audience("person").startswith(NOT_FOUND)
