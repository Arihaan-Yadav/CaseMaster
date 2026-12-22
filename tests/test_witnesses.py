import pytest

from models.witnesses import Witness


def test_witness_creation():
    witness = Witness(
        1,
        "Alex",
        "I saw someone near the house.",
        age=25,
        contact="1234567890",
    )

    assert witness.witness_id == 1
    assert witness.name == "Alex"
    assert witness.statement == "I saw someone near the house."
    assert witness.age == 25
    assert witness.contact == "1234567890"
    assert witness.linked_clues == set()


@pytest.mark.parametrize("witness_id", [0, -1])
def test_witness_rejects_non_positive_id(witness_id):
    with pytest.raises(Exception):
        Witness(witness_id, "Alex", "Statement")


@pytest.mark.parametrize(
    ("name", "statement"),
    [
        ("", "Statement"),
        ("   ", "Statement"),
        ("Alex", ""),
        ("Alex", "   "),
    ],
)
def test_witness_rejects_blank_required_fields(name, statement):
    with pytest.raises(Exception):
        Witness(1, name, statement)


def test_witness_update_statement():
    witness = Witness(1, "Alex", "Old statement.")

    witness.update_statement("New statement.")

    assert witness.statement == "New statement."


@pytest.mark.parametrize("statement", ["", "   "])
def test_witness_rejects_blank_updated_statement(statement):
    witness = Witness(1, "Alex", "Original statement.")

    with pytest.raises(Exception):
        witness.update_statement(statement)


def test_witness_linked_clues_is_a_set():
    witness = Witness(1, "Alex", "Statement.")

    witness.linked_clues.add(10)
    witness.linked_clues.add(10)

    assert witness.linked_clues == {10}
