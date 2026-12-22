from datetime import datetime  # noqa: I001
from exceptions.exceptions import InvalidNoteError


class Note:
    def __init__(self, note_id: int, content: str):
        if note_id <= 0:
            raise InvalidNoteError("Invalid note ID.")
        self.note_id = note_id

        if content.strip() == "":
            raise InvalidNoteError("Missing content.")
        self.content = content

        self.created_at = datetime.now()

    def __str__(self):
        return f"Note #{self.note_id}\nContent: {self.content}\nCreated at {self.created_at}"


def test():
    note1 = Note(1, "Checking the window footprint again.")
    print(note1)
    try:
        Note(0, "Test")
    except InvalidNoteError as e:
        print(e)

    try:
        Note(2, "   ")
    except InvalidNoteError as e:
        print(e)
    
if __name__ == "__main__":
    test()