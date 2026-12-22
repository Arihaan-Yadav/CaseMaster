import pytest

from models.clues import Clue


def test_clue_creation():
    clue = Clue(
        1,
        "PHYSICAL",
        "A fingerprint on the window.",
        location="Bedroom",
        source="Police report",
    )

    assert clue.clue_id == 1
    assert clue.clue_type == "PHYSICAL"
    assert clue.description == "A fingerprint on the window."
    assert clue.location == "Bedroom"
    assert clue.source == "Police report"
    assert clue.verified is False


@pytest.mark.parametrize(
    "clue_type",
    ["PHYSICAL", "DOCUMENT", "TESTIMONY", "DIGITAL", "OTHER"],
)
def test_valid_clue_types(clue_type):
    clue = Clue(1, clue_type, "Valid clue.")
    assert clue.clue_type == clue_type


@pytest.mark.parametrize(
    "clue_type",
    ["", "INVALID", "physical", "unknown"],
)
def test_invalid_clue_types(clue_type):
    with pytest.raises(Exception):
        Clue(1, clue_type, "Invalid clue.")


@pytest.mark.parametrize("clue_id", [0, -1])
def test_clue_rejects_non_positive_id(clue_id):
    with pytest.raises(Exception):
        Clue(clue_id, "PHYSICAL", "Description")


@pytest.mark.parametrize("description", ["", "   "])
def test_clue_rejects_blank_description(description):
    with pytest.raises(Exception):
        Clue(1, "PHYSICAL", description)


def test_clue_verify_and_unverify():
    clue = Clue(1, "DIGITAL", "A digital file.")

    assert clue.verified is False

    clue.verify()
    assert clue.verified is True

    clue.unverify()
    assert clue.verified is False
