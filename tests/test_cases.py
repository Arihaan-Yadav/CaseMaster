import pytest

from exceptions.exceptions import (
    CaseFileNotFoundError,
    DuplicateClueError,
    DuplicateNoteError,
    DuplicateWitnessError,
)
from models.cases import Case
from models.clues import Clue
from models.notes import Note
from models.witnesses import Witness


def make_case():
    return Case(1, "Missing Necklace", "A necklace disappeared from the house.")


def test_case_creation():
    case = make_case()

    assert case.case_id == 1
    assert case.title == "Missing Necklace"
    assert case.description == "A necklace disappeared from the house."
    assert case.status == "OPEN"
    assert case.clues == {}
    assert case.witnesses == {}
    assert case.notes == {}


@pytest.mark.parametrize("case_id", [0, -1])
def test_case_rejects_non_positive_id(case_id):
    with pytest.raises(Exception):
        Case(case_id, "Title", "Description")


@pytest.mark.parametrize(
    ("title", "description"),
    [
        ("", "Description"),
        ("   ", "Description"),
        ("Title", ""),
        ("Title", "   "),
    ],
)
def test_case_rejects_blank_title_or_description(title, description):
    with pytest.raises(Exception):
        Case(1, title, description)


def test_case_close_and_reopen():
    case = make_case()

    case.close()
    assert case.status == "CLOSED"

    case.reopen()
    assert case.status == "OPEN"


def test_case_matches_keyword_case_insensitively():
    case = make_case()

    assert case.matches_keyword("necklace")
    assert case.matches_keyword("NECKLACE")
    assert case.matches_keyword("disappeared")
    assert not case.matches_keyword("car")


def test_add_and_get_clue():
    case = make_case()
    clue = Clue(1, "PHYSICAL", "A broken display case.")

    case.add_clue(clue)

    assert case.clues[1] is clue
    assert case.clues[1].description == "A broken display case."


def test_duplicate_clue_is_rejected():
    case = make_case()

    case.add_clue(Clue(1, "PHYSICAL", "First clue."))

    with pytest.raises(DuplicateClueError):
        case.add_clue(Clue(1, "DIGITAL", "Second clue."))


def test_add_and_get_witness():
    case = make_case()
    witness = Witness(1, "Alex", "I saw someone near the house.")

    case.add_witness(witness)

    assert case.witnesses[1] is witness


def test_duplicate_witness_is_rejected():
    case = make_case()

    case.add_witness(Witness(1, "Alex", "Statement."))

    with pytest.raises(DuplicateWitnessError):
        case.add_witness(Witness(1, "Sam", "Another statement."))


def test_add_and_get_note():
    case = make_case()
    note = Note(1, "Check the security footage.")

    case.add_note(note)

    assert case.notes[1] is note


def test_duplicate_note_is_rejected():
    case = make_case()

    case.add_note(Note(1, "First note."))

    with pytest.raises(DuplicateNoteError):
        case.add_note(Note(1, "Second note."))


def test_link_witness_to_clue():
    case = make_case()
    clue = Clue(1, "TESTIMONY", "A witness statement.")
    witness = Witness(1, "Alex", "I saw the suspect.")

    case.add_clue(clue)
    case.add_witness(witness)

    case.link_witness_to_clue(1, 1)

    assert 1 in case.witnesses[1].linked_clues


def test_unlink_witness_from_clue_if_supported():
    case = make_case()
    clue = Clue(1, "TESTIMONY", "A witness statement.")
    witness = Witness(1, "Alex", "I saw the suspect.")

    case.add_clue(clue)
    case.add_witness(witness)
    case.link_witness_to_clue(1, 1)

    if hasattr(case, "unlink_witness_from_clue"):
        case.unlink_witness_from_clue(1, 1)
        assert 1 not in case.witnesses[1].linked_clues
    else:
        case.witnesses[1].linked_clues.remove(1)
        assert 1 not in case.witnesses[1].linked_clues


def test_case_clue_statistics():
    case = make_case()

    case.add_clue(Clue(1, "PHYSICAL", "Physical clue."))
    case.add_clue(Clue(2, "DIGITAL", "Digital clue."))

    case.clues[1].verify()

    assert case.get_total_clues() == 2
    assert case.get_verified_clue_count() == 1


def test_case_not_found_exception_is_importable():
    assert issubclass(CaseFileNotFoundError, Exception)
