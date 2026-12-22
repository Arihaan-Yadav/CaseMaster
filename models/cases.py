from datetime import datetime  # noqa: I001
from models.clues import Clue
from exceptions.exceptions import (
    CaseNotFoundError,
    DuplicateWitnessError,
    InvalidCaseError,
    DuplicateCaseError,
    DuplicateClueError,
    ClueNotFoundError,
    InvalidClueError,
    WitnessNotFoundError,
    DuplicateNoteError,
    NoteNotFoundError
)
from models.notes import Note
from models.witnesses import Witness


class Case:
    def __init__(self, case_id: int, title: str, description: str):
        if case_id <= 0:
            raise InvalidCaseError("Invalid case ID.")
        self.case_id = case_id

        if title.strip() == "":
            raise InvalidCaseError("Missing Title.")
        self.title = title

        if description.strip() == "":
            raise InvalidCaseError("Missing Description.")
        self.description = description

        self.status = "OPEN"
        self.created_at = datetime.now()
        self.clues = {}
        self.witnesses = {}
        self.notes = {}

    def close(self):
        self.status = "CLOSED"

    def reopen(self):
        self.status = "OPEN"

    def add_clue(self, clue: Clue):
        if clue.clue_id in self.clues:
            raise DuplicateClueError(f"Clue #{clue.clue_id} already exists.")
        self.clues[clue.clue_id] = clue

    def get_clue(self, clue_id: int):
        if clue_id not in self.clues:
            raise ClueNotFoundError(f"Clue #{clue_id} Not Found.")
        return self.clues[clue_id]

    def get_all_clues(self):
        return self.clues.copy()

    def remove_clue(self, clue_id: int):
        if clue_id not in self.clues:
            raise ClueNotFoundError(f"Clue #{clue_id} Not Found.")
        del self.clues[clue_id]

    def add_witness(self, witness: Witness):
        if witness.witness_id in self.witnesses:
            raise DuplicateWitnessError(f"Witness #{witness.witness_id} already exists.")
        self.witnesses[witness.witness_id] = witness

    def get_witness(self, witness_id: int):
        if witness_id not in self.witnesses:
            raise WitnessNotFoundError(f"Witness #{witness_id} Not Found.")
        return self.witnesses[witness_id]

    def get_all_witnesses(self):
        return self.witnesses.copy()

    def remove_witness(self, witness_id: int):
        if witness_id not in self.witnesses:
            raise WitnessNotFoundError(f"Witness #{witness_id} Not Found.")
        del self.witnesses[witness_id]

    def add_note(self, note: Note):
        if note.note_id in self.notes:
            raise DuplicateNoteError(f"Note #{note.note_id} already exists.")
        self.notes[note.note_id] = note

    def get_note(self, note_id: int):
        if note_id not in self.notes:
            raise NoteNotFoundError(f"Note #{note_id} Not Found.")
        return self.notes[note_id]

    def get_all_notes(self):
        return self.notes.copy()

    def remove_note(self, note_id: int):
        if note_id not in self.notes:
            raise NoteNotFoundError(f"Note #{note_id} Not Found.")
        del self.notes[note_id]

    def search_witness(self, name: str):
        result = []
        for witness in self.witnesses.values():
            if name.lower() in witness.name.lower():
                result.append(witness)
        return result

    def link_witness_to_clue(self, witness_id: int, clue_id: int):
        if witness_id not in self.witnesses:
            raise WitnessNotFoundError(f"Witness #{witness_id} Not Found.")
        
        if clue_id not in self.clues:
            raise ClueNotFoundError(f"Clue #{clue_id} Not Found.")

        self.witnesses[witness_id].linked_clues.add(clue_id)

    def search_clues(self, keyword: str):
        result = []
    
        for clue in self.clues.values():
            if keyword.lower() in clue.description.lower():
                result.append(clue)
    
        return result
    
    def get_clues_by_type(self, clue_type: str):
        result = []
    
        for clue in self.clues.values():
            if clue.clue_type == clue_type:
                result.append(clue)
    
        return result
    
    def get_verified_clues(self):
        result = []
    
        for clue in self.clues.values():
            if clue.verified:
                result.append(clue)
    
        return result
    
    def get_unverified_clues(self):
        result = []
    
        for clue in self.clues.values():
            if not clue.verified:
                result.append(clue)
    
        return result

    def matches_keyword(self, keyword: str):
        keyword = keyword.lower()
    
        return (
            keyword in self.title.lower()
            or keyword in self.description.lower()
        )

    def get_total_clues(self):
        return len(self.clues)

    def get_verified_clue_count(self):
        count = 0
        for clue in self.clues.values():
            if clue.verified:
                count += 1
        return count

    def get_unverified_clue_count(self):
        count = 0
        for clue in self.clues.values():
            if not clue.verified:
                count += 1
        return count

    def get_total_witnesses(self):
        return len(self.witnesses)

    def get_total_notes(self):
        return len(self.notes)

    def get_statistics(self):
        totl_clues = self.get_total_clues()
        totl_verified_clues = self.get_verified_clue_count()
        totl_unverified_clues = self.get_unverified_clue_count()
        totl_witnesses = self.get_total_witnesses()
        totl_notes = self.get_total_notes()

        stats_dict = {
            "status": self.status,
            "total clues": totl_clues,
            "verified": totl_verified_clues,
            "unverified": totl_unverified_clues,
            "total witnesses": totl_witnesses,
            "total notes": totl_notes
        }
        return stats_dict
            
    def __str__(self):
        return f"Case #{self.case_id}: {self.title}\nStatus: {self.status}\n{self.description}\nCreated: {self.created_at}"

class CaseManager:
    def __init__(self):
        self.cases = {}

    def add_case(self, case: Case):
        if case.case_id in self.cases:
            raise DuplicateCaseError(f"Case #{case.case_id} already exists.")
        self.cases[case.case_id] = case

    def get_all_cases(self):
        return self.cases.copy()

    def get_case(self, case_id: int):
        if case_id not in self.cases:
            raise CaseNotFoundError(f"Case #{case_id} Not Found.")

        return self.cases[case_id]

    def remove_case(self, case_id: int):
        if case_id not in self.cases:
            raise CaseNotFoundError(f"Case #{case_id} Not Found.")
        del self.cases[case_id]

    def search_cases(self, keyword: str):
        result = []
    
        for case in self.cases.values():
            if keyword.lower() in case.title.lower():
                result.append(case)
    
        return result

    def get_cases_by_status(self, status: str):
        result = []
    
        for case in self.cases.values():
            if case.status == status:
                result.append(case)
    
        return result

    def get_open_cases(self):
        result = []
    
        for case in self.cases.values():
            if case.status == "OPEN":
                result.append(case)
    
        return result

    def get_closed_cases(self):
        result = []
    
        for case in self.cases.values():
            if case.status == "CLOSED":
                result.append(case)
    
        return result

def test():
    case1 = Case(1, "The missing school trophy", "The school trophy is lost!")

    print(case1.status)
    print(case1.created_at)
    print()
    print(case1)

    manager = CaseManager()
    manager.add_case(case1)

    print(manager.cases)
    print(manager.get_all_cases())
    print(manager.get_case(1))

    try:
        manager.get_case(999)
    except CaseNotFoundError as e:
        print(e)

    case1.close()
    print(case1.status)

    case1.reopen()
    print(case1.status)

    case2 = Case(1, "Missing Wand", "The wand is gone!")

    try:
        manager.add_case(case2)
    except DuplicateCaseError as e:
        print(e)

    # Add a valid clue
    clue1 = Clue(
        1,
        "PHYSICAL",
        "A muddy footprint near the window.",
    )

    case1.add_clue(clue1)

    print(case1.clues)
    print(case1.get_clue(1))
    print(case1.get_all_clues())

    # Test duplicate clue
    clue2 = Clue(
        1,
        "TESTIMONY",
        "The name of the thief is Red John.",
    )

    try:
        case1.add_clue(clue2)
    except DuplicateClueError as e:
        print(e)

    # Test nonexistent clue
    try:
        case1.get_clue(999)
    except ClueNotFoundError as e:
        print(e)

    # Test removing a clue
    case1.remove_clue(1)
    print(case1.get_all_clues())

    # Test removing nonexistent clue
    try:
        case1.remove_clue(999)
    except ClueNotFoundError as e:
        print(e)

    # Test invalid clue type
    try:
        clue3 = Clue(  # noqa: F841
            2,
            "BANANA",
            "A suspicious banana was found at the crime scene.",
        )
    except InvalidClueError as e:
        print(e)

    witness1 = Witness(
        1,
        "John Smith",
        "I saw someone near the window."
    )
    
    case1.add_witness(witness1)
    
    print(case1.witnesses)
    print(case1.get_witness(1))
    print(case1.get_all_witnesses())

    witness2 = Witness(
        1,
        "Jane Doe",
        "I heard a loud noise."
    )
    
    try:
        case1.add_witness(witness2)
    except DuplicateWitnessError as e:
        print(e)

    try:
        case1.get_witness(999)
    except WitnessNotFoundError as e:
        print(e)
        
    case1.remove_witness(1)
    print(case1.get_all_witnesses())

    note1 = Note(
        1,
        "Check the window again."
    )

    case1.add_note(note1)

    print(case1.notes)
    print(case1.get_note(1))
    print(case1.get_all_notes())

    # Test duplicate note
    note2 = Note(
        1,
        "Check the door again."
    )

    try:
        case1.add_note(note2)
    except DuplicateNoteError as e:
        print(e)

    # Test nonexistent note
    try:
        case1.get_note(999)
    except NoteNotFoundError as e:
        print(e)

    # Test removing a note
    case1.remove_note(1)
    print(case1.get_all_notes())

    # Test removing nonexistent note
    try:
        case1.remove_note(999)
    except NoteNotFoundError as e:
        print(e)

    # Test searching witnesses
    witness3 = Witness(
        3,
        "Johnny Doe",
        "I heard a loud noise."
    )

    case1.add_witness(witness3)

    print(case1.search_witness("john"))
    print(case1.search_witness("JOHN"))
    print(case1.search_witness("xyz"))

    # Test linking witness to clue
    clue4 = Clue(
        4,
        "TESTIMONY",
        "Witness saw someone near the window."
    )

    case1.add_clue(clue4)

    case1.link_witness_to_clue(3, 4)

    print(witness3.linked_clues)

    # Test nonexistent witness
    try:
        case1.link_witness_to_clue(999, 4)
    except WitnessNotFoundError as e:
        print(e)

    # Test nonexistent clue
    try:
        case1.link_witness_to_clue(3, 999)
    except ClueNotFoundError as e:
        print(e)

    # Test updating clue description
    clue4.update_description("A muddy footprint found outside the back door.")
    assert clue4.description == "A muddy footprint found outside the back door."

    try:
        clue4.update_description("   ")
    except InvalidClueError as e:
        print(e)

    # Test searching clues
    clue5 = Clue(
        5,
        "DIGITAL",
        "A suspicious email found on the computer."
    )

    clue6 = Clue(
        6,
        "PHYSICAL",
        "A muddy shoe found near the window."
    )

    case1.add_clue(clue5)
    case1.add_clue(clue6)

    assert len(case1.search_clues("email")) == 1
    assert len(case1.search_clues("EMAIL")) == 1
    assert len(case1.search_clues("muddy")) == 2
    assert len(case1.search_clues("banana")) == 0

    # Test filtering clues by type
    physical_clues = case1.get_clues_by_type("PHYSICAL")
    digital_clues = case1.get_clues_by_type("DIGITAL")

    assert clue6 in physical_clues
    assert clue5 in digital_clues

    # Test verified/unverified clues
    clue5.verify()

    verified_clues = case1.get_verified_clues()
    unverified_clues = case1.get_unverified_clues()

    assert clue5 in verified_clues
    assert clue5 not in unverified_clues

    assert clue6 in unverified_clues
    assert clue6 not in verified_clues

    # Test optional clue details
    clue7 = Clue(
        7,
        "DOCUMENT",
        "A handwritten note found in the office.",
        "Office desk",
        "Case witness"
    )

    assert clue7.location == "Office desk"
    assert clue7.source == "Case witness"

    clue8 = Clue(
        8,
        "OTHER",
        "An unidentified object."
    )

    assert clue8.location is None
    assert clue8.source is None

    # Test removing a case
    manager.remove_case(2)
    
    assert 2 not in manager.cases
    
    try:
        manager.remove_case(999)
    except CaseNotFoundError as e:
        print(e)
    
    # Add cases for search/status testing
    case2 = Case(
        2,
        "The Missing Necklace",
        "A valuable necklace disappeared."
    )
    
    case3 = Case(
        3,
        "The Broken Window",
        "A window was damaged during the night."
    )
    
    manager.add_case(case2)
    manager.add_case(case3)
    
    # Test searching cases
    assert len(manager.search_cases("necklace")) == 1
    assert len(manager.search_cases("NECKLACE")) == 1
    assert len(manager.search_cases("window")) == 1
    assert len(manager.search_cases("banana")) == 0
    
    # Test cases by status
    case2.close()
    
    open_cases = manager.get_open_cases()
    closed_cases = manager.get_closed_cases()
    
    assert case3 in open_cases
    assert case2 in closed_cases
    
    assert case2 not in open_cases
    assert case3 not in closed_cases
    
    # Test get_cases_by_status
    assert case2 in manager.get_cases_by_status("CLOSED")
    assert case3 in manager.get_cases_by_status("OPEN")

    # Test updating clue description
    clue4.update_description("A muddy footprint found outside the back door.")

    assert clue4.description == "A muddy footprint found outside the back door."

    try:
        clue4.update_description("   ")
    except InvalidClueError as e:
        print(e)

    # Test searching clues
    clue5 = Clue(
        5,
        "DIGITAL",
        "A suspicious email found on the computer."
    )

    clue6 = Clue(
        6,
        "PHYSICAL",
        "A muddy shoe found near the window."
    )

    case1.add_clue(clue5)
    case1.add_clue(clue6)

    assert len(case1.search_clues("email")) == 1
    assert len(case1.search_clues("EMAIL")) == 1
    assert len(case1.search_clues("muddy")) == 2
    assert len(case1.search_clues("banana")) == 0

    # Test filtering clues by type
    physical_clues = case1.get_clues_by_type("PHYSICAL")
    digital_clues = case1.get_clues_by_type("DIGITAL")

    assert clue6 in physical_clues
    assert clue5 in digital_clues

    # Test verified/unverified clues
    clue5.verify()

    verified_clues = case1.get_verified_clues()
    unverified_clues = case1.get_unverified_clues()

    assert clue5 in verified_clues
    assert clue5 not in unverified_clues

    assert clue6 in unverified_clues
    assert clue6 not in verified_clues

    # Test optional clue details
    clue7 = Clue(
        7,
        "DOCUMENT",
        "A handwritten note found in the office.",
        "Office desk",
        "Case witness"
    )

    assert clue7.location == "Office desk"
    assert clue7.source == "Case witness"

    clue8 = Clue(
        8,
        "OTHER",
        "An unidentified object."
    )

    assert clue8.location is None
    assert clue8.source is None

    # Test case statistics
    assert case1.get_total_clues() == 3
    assert case1.get_verified_clue_count() == 1
    assert case1.get_unverified_clue_count() == 2
    assert case1.get_total_witnesses() == 1
    assert case1.get_total_notes() == 0
    
    stats = case1.get_statistics()
    
    assert stats["status"] == "OPEN"
    assert stats["total clues"] == 3
    assert stats["verified"] == 1
    assert stats["unverified"] == 2
    assert stats["total witnesses"] == 1
    assert stats["total notes"] == 0


if __name__ == "__main__":
    test()