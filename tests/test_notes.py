import pytest

from models.notes import Note


def test_note_creation():
    note = Note(1, "Check the security footage.")

    assert note.note_id == 1
    assert note.content == "Check the security footage."
    assert note.created_at is not None


@pytest.mark.parametrize("note_id", [0, -1])
def test_note_rejects_non_positive_id(note_id):
    with pytest.raises(Exception):
        Note(note_id, "Valid note.")


@pytest.mark.parametrize("content", ["", "   "])
def test_note_rejects_blank_content(content):
    with pytest.raises(Exception):
        Note(1, content)


def test_note_content_can_be_updated():
    note = Note(1, "Original content.")

    note.content = "Updated content."

    assert note.content == "Updated content."
