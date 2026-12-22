from datetime import datetime  # noqa: I001
from exceptions.exceptions import InvalidClueError


class Clue:
    VALID_TYPES = ("PHYSICAL", "DOCUMENT", "TESTIMONY", "DIGITAL", "OTHER")

    def __init__(
        self,
        clue_id: int,
        clue_type: str,
        description: str,
        location: str | None = None,
        source: str | None = None
    ):
        if clue_id <= 0:
            raise InvalidClueError("Invalid clue ID.")
        self.clue_id = clue_id

        if description.strip() == "":
            raise InvalidClueError("Missing description")
        self.description = description

        self.verified = False
        self.created_at = datetime.now()

        if clue_type not in self.VALID_TYPES:
            raise InvalidClueError("Invalid clue type.")
        self.clue_type = clue_type

        self.location = location
        self.source = source

    def verify(self):
        self.verified = True

    def unverify(self):
        self.verified = False

    def update_description(self, new_description: str):
        if new_description.strip() == "":
            raise InvalidClueError("Missing new description.")
        self.description = new_description

    def __str__(self):
        status = "VERIFIED" if self.verified else "UNVERIFIED"

        return (
            f"Clue #{self.clue_id}: {self.description}\n"
            f"Type: {self.clue_type}\n"
            f"Status: {status}\n"
            f"Created: {self.created_at}"
        )