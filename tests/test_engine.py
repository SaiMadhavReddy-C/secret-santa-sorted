import pytest

from santa_engine import generate_assignments


def validate(assignments):
    givers = set(assignments)
    recipients = set(assignments.values())

    assert givers == recipients
    assert len(assignments) == len(recipients)

    for giver, recipient in assignments.items():
        assert giver != recipient


def test_basic_assignment():
    people = ["A", "B", "C", "D", "E"]

    result = generate_assignments(people)

    validate(result)


def test_exclusions_are_respected():
    people = ["A", "B", "C", "D"]

    exclusions = {
        "A": ["B"],
        "C": ["D"],
    }

    result = generate_assignments(people, exclusions)

    validate(result)

    assert result["A"] != "B"
    assert result["C"] != "D"


def test_only_two_participants():
    result = generate_assignments(["A", "B"])

    validate(result)

    assert result["A"] == "B"
    assert result["B"] == "A"


def test_duplicate_names_rejected():
    with pytest.raises(ValueError):
        generate_assignments(["Alex", "alex"])


def test_single_participant_rejected():
    with pytest.raises(ValueError):
        generate_assignments(["Alex"])


def test_impossible_assignment_rejected():
    people = ["A", "B", "C"]

    exclusions = {
        "A": ["B", "C"],
    }

    with pytest.raises(ValueError):
        generate_assignments(people, exclusions)


def test_unknown_exclusion_rejected():
    with pytest.raises(ValueError):
        generate_assignments(
            ["A", "B", "C"],
            {"A": ["Unknown"]},
        )


def test_dropout_recovery_preserves_valid_assignments():
    from santa_engine import regenerate_after_dropout

    previous = {
        "A": "B",
        "B": "C",
        "C": "D",
        "D": "A",
    }

    result = regenerate_after_dropout(
        previous,
        ["A", "B", "C"],
    )

    assert set(result) == {"A", "B", "C"}
    assert set(result.values()) == {"A", "B", "C"}
    assert all(giver != recipient for giver, recipient in result.items())
    assert result["A"] == "B"
    assert result["B"] == "C"
    assert "D" not in str(result)


def test_dropout_recovery_respects_exclusions():
    from santa_engine import regenerate_after_dropout

    previous = {"A": "B", "B": "C", "C": "A"}

    result = regenerate_after_dropout(
        previous,
        ["A", "B", "C"],
        exclusions={"A": ["B"]},
    )

    assert result["A"] != "B"
    assert len(set(result.values())) == 3
    assert all(giver != recipient for giver, recipient in result.items())


def test_dropout_recovery_preserves_valid_assignments():
    from santa_engine import regenerate_after_dropout

    previous = {
        "A": "B",
        "B": "C",
        "C": "D",
        "D": "A",
    }

    result = regenerate_after_dropout(
        previous,
        ["A", "B", "C"],
    )

    assert set(result) == {"A", "B", "C"}
    assert set(result.values()) == {"A", "B", "C"}
    assert all(giver != recipient for giver, recipient in result.items())
    assert result["A"] == "B"
    assert result["B"] == "C"
    assert "D" not in str(result)


def test_dropout_recovery_respects_exclusions():
    from santa_engine import regenerate_after_dropout

    previous = {"A": "B", "B": "C", "C": "A"}

    result = regenerate_after_dropout(
        previous,
        ["A", "B", "C"],
        exclusions={"A": ["B"]},
    )

    assert result["A"] != "B"
    assert len(set(result.values())) == 3
    assert all(giver != recipient for giver, recipient in result.items())
