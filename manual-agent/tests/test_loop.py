"""Тести циклу без звернень до API: рішення моделі підміняє сценарій."""

from agent.loop import run_agent


def scripted(decisions):
    queue = iter(decisions)

    def decide(goal, observations, step, max_steps):
        return next(queue)

    return decide


def test_lookup_and_audience_then_finish():
    decide = scripted([
        {
            "action": "lookup_c4_concept",
            "arguments": {"name": "container"},
            "decision_summary": "Потрібні дані про рівень Container.",
        },
        {
            "action": "get_audience",
            "arguments": {"level": "container"},
            "decision_summary": "Потрібна цільова аудиторія рівня Container.",
        },
        {
            "action": "finish",
            "arguments": {"answer": "Рівень Container призначений для технічної аудиторії."},
            "decision_summary": "Усі необхідні факти зібрано.",
        },
    ])
    state = run_agent("Що таке Container і для кого він?", decide=decide)
    assert state.stop_reason == "finish"
    assert state.step == 3
    assert state.actions == 2
    assert state.llm_calls == 3
    assert state.observations[0].startswith("container:")
    assert state.observations[1].startswith("container audience:")


def test_stops_at_max_steps():
    def endless(goal, observations, step, max_steps):
        return {"action": "lookup_c4_concept", "arguments": {"name": "code"}}

    state = run_agent("Зациклитися", decide=endless, max_steps=3, max_llm_calls=10)
    assert state.stop_reason == "max_steps"
    assert state.step == 3
    assert state.actions == 3


def test_stops_at_max_llm_calls():
    def endless(goal, observations, step, max_steps):
        return {"action": "lookup_c4_concept", "arguments": {"name": "code"}}

    state = run_agent("Ліміт викликів", decide=endless, max_steps=8, max_llm_calls=2)
    assert state.stop_reason == "max_llm_calls"
    assert state.llm_calls == 2
    assert state.step == 2


def test_invalid_action_becomes_observation():
    decide = scripted([
        {"action": "rm_rf", "arguments": {}},
        {"action": "finish", "arguments": {"answer": "ok"}},
    ])
    state = run_agent("Тест відхилення", decide=decide)
    assert state.observations[0].startswith("ERROR: unknown action")
    assert state.actions == 0
    assert state.stop_reason == "finish"
