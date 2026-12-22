import json  # noqa: I001
from datetime import datetime
from pathlib import Path
from exceptions.exceptions import CaseFileNotFoundError, CorruptedOrInvalidFileError
from models.cases import Case
from models.clues import Clue
from models.witnesses import Witness
from models.notes import Note


def save_case(case: Case, file_path: str):
    clue_data = [
        {
            "clue_id": clue.clue_id,
            "clue_type": clue.clue_type,
            "description": clue.description,
            "verified": clue.verified,
            "created_at": clue.created_at.isoformat(),
            "location": clue.location,
            "source": clue.source
        }
        for clue in case.clues.values()
    ]

    witness_data = [
        {
            "witness_id": witness.witness_id,
            "name": witness.name,
            "statement": witness.statement,
            "age": witness.age,
            "contact": witness.contact,
            "linked_clues": list(witness.linked_clues)
        }
        for witness in case.witnesses.values()
    ]

    note_data = [
        {
            "note_id": note.note_id,
            "content": note.content,
            "created_at": note.created_at.isoformat()
        }
        for note in case.notes.values()
    ]
    
    case_data = {
        "case_id": case.case_id,
        "title": case.title,
        "description": case.description,
        "status": case.status,
        "created_at": case.created_at.isoformat(),
        "clues": clue_data,
        "witnesses": witness_data,
        "notes": note_data
    }

    cases_folder = Path(__file__).parent / "cases"
    cases_folder.mkdir(exist_ok=True)
    
    case_path = cases_folder / file_path
    with open(case_path, "w") as file:
        json.dump(case_data, file, indent=4)

def load_case(file_path: str):
    cases_folder = Path(__file__).parent / "cases"
    case_path = cases_folder / file_path
    try:
        with open(case_path, "r") as file:
            red_case_data = json.load(file)
    
        case = Case(
            red_case_data['case_id'],
            red_case_data['title'],
            red_case_data['description']
        )
        case.status = red_case_data['status']
        case.created_at = datetime.fromisoformat(red_case_data['created_at'])
    
        for clue in red_case_data['clues']:
            clue_clue = Clue(
                clue['clue_id'],
                clue['clue_type'],
                clue['description'],
                clue['location'],
                clue['source']
            )
            clue_clue.verified = clue['verified']
            clue_clue.created_at = datetime.fromisoformat(clue['created_at'])
            case.add_clue(clue_clue)
    
        for witness in red_case_data['witnesses']:
            witness_witness = Witness(
                witness['witness_id'],
                witness['name'],
                witness['statement'],
                witness['age'],
                witness['contact'],
            )
            witness_witness.linked_clues = set(witness['linked_clues'])
            case.add_witness(witness_witness)
    
        for note in red_case_data['notes']:
            note_note = Note(
                note['note_id'],
                note['content']
            )
            note_note.created_at = datetime.fromisoformat(note['created_at'])
            case.add_note(note_note)
    except FileNotFoundError:
        raise CaseFileNotFoundError("The case file you gave does not exist.. Or does it??")
    except json.JSONDecodeError:
        raise CorruptedOrInvalidFileError("The case file you gave is either corrupted or invalid.. Or is it??")
    except (KeyError, ValueError, TypeError):
        raise CorruptedOrInvalidFileError("The case file contains invalid data.. Or does it??")
    else:
        return case

def test():
    case = Case(
        1,
        "The Missing Necklace",
        "A necklace disappeared from the house."
    )

    case.status = "CLOSED"

    clue = Clue(
        1,
        "PHYSICAL",
        "A muddy footprint found near the window.",
        "Bedroom",
        "Police"
    )
    clue.verify()

    witness = Witness(
        1,
        "John",
        "I saw someone near the bedroom.",
        35,
        "9876543210"
    )
    witness.linked_clues = {1}

    note = Note(
        1,
        "The footprint matches the suspect's shoe."
    )

    original_case_created_at = case.created_at
    original_clue_created_at = clue.created_at
    original_note_created_at = note.created_at

    case.add_clue(clue)
    case.add_witness(witness)
    case.add_note(note)

    save_case(case, "case.json")

    loaded_case = load_case("case.json")

    # Case
    assert isinstance(loaded_case, Case)
    assert loaded_case.case_id == case.case_id
    assert loaded_case.title == case.title
    assert loaded_case.description == case.description
    assert loaded_case.status == "CLOSED"
    assert loaded_case.created_at == original_case_created_at

    # Clue
    loaded_clue = loaded_case.clues[1]

    assert isinstance(loaded_clue, Clue)
    assert loaded_clue.clue_id == clue.clue_id
    assert loaded_clue.clue_type == clue.clue_type
    assert loaded_clue.description == clue.description
    assert loaded_clue.verified is True
    assert loaded_clue.location == clue.location
    assert loaded_clue.source == clue.source
    assert loaded_clue.created_at == original_clue_created_at

    # Witness
    loaded_witness = loaded_case.witnesses[1]

    assert isinstance(loaded_witness, Witness)
    assert loaded_witness.witness_id == witness.witness_id
    assert loaded_witness.name == witness.name
    assert loaded_witness.statement == witness.statement
    assert loaded_witness.age == witness.age
    assert loaded_witness.contact == witness.contact
    assert loaded_witness.linked_clues == {1}

    # Note
    loaded_note = loaded_case.notes[1]

    assert isinstance(loaded_note, Note)
    assert loaded_note.note_id == note.note_id
    assert loaded_note.content == note.content
    assert loaded_note.created_at == original_note_created_at

    print("Load Case, Clue, Witness, and Note test passed!")

def test_file_not_found():
    try:
        load_case("does_not_exist.json")
        assert False
    except CaseFileNotFoundError:
        pass

    print("File not found test passed!")


def test_invalid_json():
    cases_folder = Path(__file__).parent / "cases"
    invalid_file = cases_folder / "invalid_case.json"

    with open(invalid_file, "w") as file:
        file.write("{ this is not valid JSON")

    try:
        load_case("invalid_case.json")
        assert False
    except CorruptedOrInvalidFileError:
        pass

    print("Invalid JSON test passed!")


def test_invalid_data():
    cases_folder = Path(__file__).parent / "cases"
    invalid_file = cases_folder / "invalid_data.json"

    invalid_data = {
        "title": "The Missing Necklace",
        "description": "A necklace disappeared.",
        "status": "OPEN",
        "created_at": "2026-12-18T20:00:00",
        "clues": [],
        "witnesses": [],
        "notes": []
    }

    with open(invalid_file, "w") as file:
        json.dump(invalid_data, file, indent=4)

    try:
        load_case("invalid_data.json")
        assert False
    except CorruptedOrInvalidFileError:
        pass

    print("Invalid data test passed!")

if __name__ == "__main__":
    test()
    test_file_not_found()
    test_invalid_json()
    test_invalid_data()