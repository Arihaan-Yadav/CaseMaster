import json

import pytest

from models.cases import Case
from models.clues import Clue
from models.notes import Note
from models.witnesses import Witness
from storage.json_storage import load_case, save_case


def build_case():
    case = Case(
        1,
        "Missing Necklace",
        "A necklace disappeared from the house.",
    )

    clue = Clue(
        1,
        "PHYSICAL",
        "A broken lock.",
        location="Front door",
        source="Police report",
    )
    clue.verify()

    witness = Witness(
        1,
        "Alex",
        "I heard a noise at midnight.",
        age=25,
        contact="1234567890",
    )

    note = Note(1, "Check the camera footage.")

    case.add_clue(clue)
    case.add_witness(witness)
    case.add_note(note)
    case.link_witness_to_clue(1, 1)

    return case


def test_save_and_load_case_round_trip(tmp_path):
    case = build_case()

    filename = tmp_path / "case.json"

    save_case(case, filename)
    loaded = load_case(filename)

    assert loaded.case_id == case.case_id
    assert loaded.title == case.title
    assert loaded.description == case.description
    assert loaded.status == case.status

    assert loaded.clues[1].clue_type == "PHYSICAL"
    assert loaded.clues[1].verified is True
    assert loaded.clues[1].location == "Front door"
    assert loaded.clues[1].source == "Police report"

    assert loaded.witnesses[1].name == "Alex"
    assert loaded.witnesses[1].statement == "I heard a noise at midnight."
    assert loaded.witnesses[1].age == 25
    assert loaded.witnesses[1].contact == "1234567890"
    assert loaded.witnesses[1].linked_clues == {1}

    assert loaded.notes[1].content == "Check the camera footage."


def test_save_creates_json_file(tmp_path):
    case = build_case()
    filename = tmp_path / "case.json"

    save_case(case, filename)

    assert filename.exists()

    data = json.loads(filename.read_text(encoding="utf-8"))
    assert isinstance(data, dict)


def test_load_missing_file_raises_error(tmp_path):
    missing_file = tmp_path / "missing.json"

    with pytest.raises(Exception):
        load_case(missing_file)


def test_load_invalid_json_raises_error(tmp_path):
    invalid_file = tmp_path / "invalid.json"
    invalid_file.write_text("{not valid json", encoding="utf-8")

    with pytest.raises(Exception):
        load_case(invalid_file)


def test_load_invalid_case_data_raises_error(tmp_path):
    invalid_file = tmp_path / "invalid_case.json"
    invalid_file.write_text(
        json.dumps({"this": "is not a valid case"}),
        encoding="utf-8",
    )

    with pytest.raises(Exception):
        load_case(invalid_file)
