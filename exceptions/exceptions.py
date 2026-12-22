class CaseNotFoundError(Exception):
    pass

class InvalidCaseError(Exception):
    pass

class DuplicateCaseError(Exception):
    pass

class InvalidClueError(Exception):
    pass

class DuplicateClueError(Exception):
    pass

class ClueNotFoundError(Exception):
    pass

class InvalidWitnessError(Exception):
    pass

class DuplicateWitnessError(Exception):
    pass

class WitnessNotFoundError(Exception):
    pass

class InvalidNoteError(Exception):
    pass

class DuplicateNoteError(Exception):
    pass

class NoteNotFoundError(Exception):
    pass

class CaseFileNotFoundError(Exception):
    pass

class CorruptedOrInvalidFileError(Exception):
    pass

class AuthenticationError(Exception):
    pass

class PasswordAlreadySetError(AuthenticationError):
    pass

class NoPasswordSetError(AuthenticationError):
    pass

class InvalidPasswordError(AuthenticationError):
    pass

class PasswordTooShortError(AuthenticationError):
    pass