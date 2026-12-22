from exceptions.exceptions import InvalidWitnessError


class Witness:
    def __init__(self, witness_id: int, name: str, statement: str, age: int | None = None, contact: str | None = None):
        if witness_id <= 0:
            raise InvalidWitnessError("Invalid witness ID.")
        self.witness_id = witness_id

        if name.strip() == "":
            raise InvalidWitnessError("Missing witness name.")
        self.name = name

        if statement.strip() == "":
            raise InvalidWitnessError("Missing statement.")
        self.statement = statement
        
        self.linked_clues = set()
        self.age = age
        self.contact = contact

    def update_statement(self, new_statement: str):
        if new_statement.strip() == "":
            raise InvalidWitnessError("Missing new statement.")
        self.statement = new_statement

    def __str__(self):
        return f"Witness {self.witness_id}: {self.name}\nStatement: {self.statement}."


def test():
    witness1 = Witness(
            1,
            "John Smith",
            "I saw someone near the window."
        )
    
    print(witness1)
    
    try:
        Witness(0, "John Smith", "I saw someone near the window.")
    except InvalidWitnessError as e:
        print(e)

    try:
        Witness(2, "", "I saw someone near the window.")
    except InvalidWitnessError as e:
        print(e)

    try:
        Witness(3, "John Smith", "    ")
    except InvalidWitnessError as e:
        print(e)

    # Test updating witness statement
    witness1.update_statement("I saw someone leave through the back door.")
    print(witness1.statement)

    # Test invalid updated statement
    try:
        witness1.update_statement("   ")
    except InvalidWitnessError as e:
        print(e)

    # Test optional witness details
    witness2 = Witness(
        2,
        "Jane Doe",
        "I heard a loud noise.",
        35,
        "+919876543210"
    )

    assert witness2.age == 35
    assert witness2.contact == "+919876543210"

    # Test witness without optional details
    witness3 = Witness(
        3,
        "Alex Brown",
        "I saw a car outside."
    )

    assert witness3.age is None
    assert witness3.contact is None

if __name__ == "__main__":
    test()