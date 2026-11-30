from src.record_log import add_attempt


def test_independent_histories():
    first = add_attempt(80)
    second = add_attempt(95)
    assert first == [80]
    assert second == [95]


def test_appends_to_existing_history():
    existing = [60]
    updated = add_attempt(90, existing)
    assert updated == [60, 90]
